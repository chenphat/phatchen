---
name: intercompany-reconciliation
description: "Reconciles intercompany balances and transactions between group entities, identifies mismatches (timing, FX, missing invoices), proposes settlements and prepares elimination entries. Use when someone mentions intercompany, related-party balances between subsidiaries, IC mismatches, due to/due from, or group eliminations."
---

# 27 · Reconcile intercompany transactions

*Category: Accounting & close. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- IC balances from each entity by counterparty
- IC transaction listings
- FX rates and agreed settlement currency

## Workflow

1. Build a matrix of balances: each entity's receivable vs the counterparty's payable.
2. Match transactions; classify differences as timing (in transit), FX, missing booking, wrong counterparty or dispute.
3. Agree corrections with both entities and post before consolidation.
4. Prepare elimination entries for balances, revenue/cost and unrealised profit.
5. Report open items and ageing; propose netting/settlement.

## Output

- IC matrix with differences
- Difference analysis by cause
- Correcting and elimination journals

## Quality checks before handing over

- Matrix nets to zero after corrections
- FX differences explained
- Transfer pricing basis consistent

## Common pitfalls

- Forcing one side to match without investigation
- Ignoring IC in transit

## Related skills

- `consolidated-group-reporting` (16 · Build consolidated group reports)
- `transfer-pricing-documentation` (43 · Transfer pricing documentation)
- `account-reconciliation-review` (23 · Review account reconciliations)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
