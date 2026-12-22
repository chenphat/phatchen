---
name: customer-profitability
description: "Analyses profitability by customer or customer segment using activity-based costing for cost-to-serve (orders, deliveries, support, returns, payment terms), producing customer P&Ls and whale curves. Use when someone asks which customers make money, cost to serve, customer P&L, ABC by customer, or how to reprice or restructure customer terms."
---

# 63 · Customer profitability analysis

*Category: Analysis & research. Part of the finance-100 skill set.*

## Gather first

Ask only for what is missing; proceed with stated assumptions where the user prefers speed.

- Revenue and discounts by customer
- Product costs
- Activity data (orders, deliveries, calls, returns)
- Cost pools for service activities

## Workflow

1. Compute gross margin by customer after discounts/rebates.
2. Identify service activities and cost pools; choose cost drivers; compute activity rates = pool cost / driver volume.
3. Assign cost-to-serve to customers by driver usage.
4. Include financing cost of payment terms.
5. Rank customers; build a whale curve (cumulative profit).
6. Recommend actions: repricing, minimum order, terms, service level changes.

## Output

Customer P&L table, activity rate table, whale curve, recommendations.

## Quality checks before handing over

- Total assigned costs reconcile to cost pools
- Driver data reliable

## Common pitfalls

- Allocating by revenue, which hides cost-to-serve
- Dropping customers who cover fixed costs

## Related skills

- `product-sku-margin` (64 · Product & SKU margin analysis)
- `segment-cost-center-reporting` (17 · Segment and cost center reporting)
- `unit-economics-analysis` (55 · Unit economics analysis (CAC, LTV, payback))

## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
