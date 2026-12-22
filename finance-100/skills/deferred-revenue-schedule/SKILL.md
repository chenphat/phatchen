---
name: deferred-revenue-schedule
description: "Manages deferred (unearned) revenue and contract liability schedules: billings, recognition pattern, roll-forward and reconciliation to GL and contracts. Use when someone bills in advance, sells subscriptions, maintenance, memberships, tuition or annual contracts and needs to track unearned revenue or contract liabilities."
---

# 30 · Manage deferred revenue schedules

*Category: Accounting & close. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Billing data by contract with service periods
- Recognition method (ratably, milestones, usage)
- Prior schedule

## Workflow

1. Build a contract-level schedule: billing date, amount, service start/end, monthly recognition.
2. Recognise revenue per method for the period; compute closing deferred balance.
3. Prepare roll-forward: opening + billings − recognised ± adjustments = closing.
4. Split current vs non-current portion.
5. Reconcile to GL and investigate differences; check cancellations and refunds.

## Output

- Contract-level deferral schedule
- Roll-forward table
- Monthly journal and current/non-current split

## Quality checks before handing over

- Roll-forward agrees to GL
- Recognition stops at service end

## Common pitfalls

- Recognising full invoice on billing
- Not handling cancellations

## Related skills

- `revenue-recognition-memo` (28 · Draft revenue recognition memos (ASC 606 / IFRS 15))
- `accrual-prepayment-schedules` (25 · Prepare accrual and prepayment schedules)

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
