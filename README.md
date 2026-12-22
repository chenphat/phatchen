# phatchen: finance-100

**100 Claude skills for finance professionals.** They are based on the "100 Claude Use Cases for Finance" map and cover 12 areas:

| # | Area | Skills |
|---|---|---|
| 01–10 | FP&A · Financial planning | budget, rolling forecast, scenarios, driver models, headcount, capex, 13-week cash, variance, KPIs, working capital |
| 11–20 | Reporting & presentations | management report, board deck, IR, exec summary, P&L commentary, consolidation, segments, bridges, slides, finance-team review |
| 21–30 | Accounting & close | close checklist, journals, reconciliations, COA, accruals, fixed assets, intercompany, IFRS 15, IFRS 16, deferred revenue |
| 31–38 | Treasury & cash | daily cash, liquidity, bank rec, FX hedging, covenants, investment policy, payment runs, credit facilities |
| 39–45 | Tax | provision, VAT/GST, deferred tax, R&D/incentives, transfer pricing, tax calendar, IFRS vs GAAP |
| 46–50 | Communication | business-partner updates, emails, agendas/minutes, newsletters, vendor negotiation |
| 51–60 | Strategic finance | 3-statement, DCF, LBO, pricing, unit economics, CVP/break-even, NPV/IRR, cost optimisation, ZBB, strategy narrative |
| 61–70 | Analysis & research | benchmarking, industry, customer profitability, SKU margin, make vs buy, M&A screening, due diligence, PMI, business case, TAM |
| 71–80 | Audit & compliance | PBC packs, ICFR/RCM, policy memos, regulatory filings, compliance training, risk frameworks, auditor queries, control testing, audit committee, IFRS transition |
| 81–88 | Process & automation | SOPs, ERP, process maps, RPA, tech stack, transformation, report templates, fast close |
| 89–95 | Data & technology | SQL, spreadsheet formulas, data cleaning, dataviz, insight narratives, MCP connectors, Python |
| 96–100 | People & training | onboarding, training decks, FAQs, job descriptions, performance frameworks |

The full list is in [finance-100/CATALOGUE.md](finance-100/CATALOGUE.md).

## Install (Claude Code)

```
/plugin install finance-100 --marketplace chenphat/phatchen
```

Or add the marketplace first, then install:

```
/plugin marketplace add chenphat/phatchen
/plugin install finance-100@phatchen
```

Skills load automatically when a request matches them, for example "build me a 13-week cash flow" or "what's the break-even for this product". You can also call one directly, such as `/finance-100:breakeven-contribution-margin`.

To use a single skill in Claude.ai, zip its folder (for example `finance-100/skills/budget-vs-actual-variance/`) and upload it under Settings → Capabilities → Skills.

## How each skill is structured

Each `SKILL.md` has these sections:

- **Gather first**: the inputs to ask for
- **Workflow**: numbered professional steps, with formulas where they matter
- **Output**: the deliverable format
- **Quality checks**: tie-outs to do before handing over
- **Common pitfalls**
- **Related skills**
- **Professional guardrails**, the same in every skill:
  - IFRS/CIFRS-first
  - show working
  - human sign-off
  - confidentiality
  - a **teaching mode** that adds a worked example and answer key for lecturers and students

## Editing and rebuilding

The skills are generated from data files, so edit the data and rebuild instead of editing `SKILL.md` directly:

```
tools/skilldata/cat_01_fpa.py … cat_12_people.py   # content
tools/build_skills.py                             # renderer + validator
python3 tools/build_skills.py                     # rebuild all 100
```

The builder checks that skills are numbered 1–100, that names are unique and valid, that descriptions are no longer than 1,024 characters, that each skill has enough checks and pitfalls, and that every related-skill link exists.

## Caveats

Outputs are drafts for qualified review. Tax rates, filing deadlines and local regulations (for example GDT, ACAR, SERC and NBC in Cambodia) change over time, so verify them against current official sources.
