# Skill library review: from "10 Claude Skills for Controllers" to an advanced ISA/ISQM/IESBA/IES suite

*Reviewed 15 Dec 2026. Source: the infographic "10 Claude Skills for Controllers" (Nicolas Boucher), compared with the skills installed in this workspace and the skills in this repository.*

## 1. What the infographic covers

| # | Skill | Plugin | Focus | Standard depth |
|---|---|---|---|---|
| 1 | close-management | Finance | Month-end close sequencing, dependencies, blockers | Process; no standards |
| 2 | journal-entry-prep | Finance | Accruals, prepaids, depreciation with Dr/Cr and support | Basic IFRS/GAAP mechanics |
| 3 | reconciliation | Finance | GL vs bank, subledger, third-party data | Process |
| 4 | variance-analysis | Finance | Drivers, commentary, waterfall | FP&A |
| 5 | financial-statements | Finance | P&L, BS, CF with comparatives | Presentation |
| 6 | audit-support | Finance | Samples, testing workpapers, audit preparation | Generic (often SOX/PCAOB-oriented) |
| 7 | sox-testing | Finance | Control tests, samples, deficiency classification | SOX/PCAOB, not ISA |
| 8 | validate-data | Data | QA of analyses | Data quality |
| 9 | explore-data | Data | Profiling files | Data quality |
| 10 | skill-creator | — | Turn your own checklists into skills | Meta |

**Assessment.** These are good **preparer-side, controller-level** skills. They are built around **US practice (SOX/PCAOB)** and do not address:
- the **ISAs** (risk assessment, evidence, estimates, groups, reporting);
- the firm-level **ISQM 1/2** system;
- **IESBA** ethics and independence;
- **IES** competence;
- the effective-date changes in 2026–2027 (ISA 240 (Revised), ISA 570 (Revised 2024), the PTE/PIE amendments, ISSA 5000, IFRS 18);
- the Cambodian regulatory overlay (ACAR, KICPAA, CIFRS, NBC, SERC, GDT, CAFIU).

## 2. What this workspace already has (beyond the infographic)

| Infographic skill | Advanced equivalent already installed |
|---|---|
| close-management | `month-end-close-orchestration`, `month-end-close-agents` |
| journal-entry-prep | `technical-accounting-memo`, `accruals-provisions-review`, `fixed-assets-capex`, `revenue-recognition-606-ifrs-15` |
| reconciliation | `balance-sheet-reconciliation`, `cash-flow-forecast-treasury`, `consolidation-intercompany` |
| variance-analysis | `flux-variance-analysis`, `budget-vs-actual`, `analytical-review-flux` (auditor side) |
| financial-statements | `financial-statement-preparation`, `ifrs-18-presentation-transition`, `cifrs-vs-smes-3e-comparison`, `cifrs-smes-3e-*`, `inpas-nonprofit-reporting` |
| audit-support | `audit-readiness-pbc`, `audit-workpaper-builder`, `materiality-sampling` |
| sox-testing | `internal-controls-sox`, `sox-icfr-testing`, `internal-control-framework-design` (COSO), `controls-understanding-walkthroughs`, `tests-of-controls-deficiencies` (ISA 330/265), `it-controls-itgc-service-orgs` |
| validate-data / explore-data | `journal-entry-testing` (full-population analytics), `analytical-review-flux` |
| — (not in the infographic) | `isa-315-risk-assessment`, `isa-updates-2025-2027`, `isqm-quality-management`, `iesba-code-ethics-independence`, `ies-education-standards`, `audit-client-acceptance-continuance`, `going-concern-assessment`, account-area audit skills, and `isa-audit` (the hub in this repository) |

## 3. Gaps found against the ISA lifecycle

| Audit phase / standard | Covered before? | Gap |
|---|---|---|
| ISQM 1/2, ISA 220 | Yes | — |
| IESBA Code, IES | Yes | — |
| ISA 210/510, acceptance | Yes | — |
| ISA 315, 240 lens | Yes | — |
| ISA 330/265 controls | Yes | — |
| **ISA 540 (Revised) estimates; ISA 620/500 experts** | Partly (only ECL and provisions as topics) | **No general estimates or experts methodology** |
| **ISA 600 (Revised) groups** | Mentioned only in isa-updates | **No group or component workflow** |
| **ISA 550 related parties; ISA 250 laws; NOCLAR; AML** | Scattered | **No dedicated skill**, although these are high risk in Cambodia |
| ISA 570 going concern | Yes | — |
| **ISA 450/560/580/260 completion** | Partly (SUM on the client side in audit-readiness-pbc) | **No auditor completion and stand-back skill** |
| **ISA 700/701/705/706/710/720 reporting** | No | **No opinion or report skill**, although the 2026–27 report changes are significant |
| **ISSA 5000 / IESSA** | Mentioned only | **No sustainability assurance workflow** |

## 4. What was built and updated

| Action | Skill | What it adds |
|---|---|---|
| **New** | `isa-540-accounting-estimates` | IRFs for estimates, the three response approaches, a bias framework, management's vs auditor's experts (2026 ISA 620 / IESBA amendments), an assumption challenge table, Cambodian estimates (ECL vs NBC, land valuation, severance) |
| **New** | `isa-600-group-audits` | Risk-based scoping matrix, component PM and aggregation risk, two-way communication, evidence of GEP review, a checklist for Cambodian component auditors |
| **New** | `related-parties-laws-noclar` | ISA 550 independent sources (MOC registry, GDT TP disclosures), ISA 250 category (a)/(b) matrix with Cambodian laws, NOCLAR 9-step, AML/CAFIU and tipping-off coordination |
| **New** | `audit-completion-evaluation` | A 15-step completion sequence with owners, an SUD template with qualitative flags, ISA 560/580, the stand-back questions, a completion memo, 60-day assembly |
| **New** | `auditor-reporting-isa-700-series` | Opinion decision tree, going concern reporting matrix (old vs Revised 2024), KAM funnel and template (fraud KAMs), ISA 705 quantification, a 10-point pre-issuance checklist, Cambodian filing |
| **New** | `issa-5000-sustainability-assurance` | Limited vs reasonable assurance, GHG Scope 1–3 focus areas, IESSA, report elements, a firm readiness checklist for Cambodia |
| **Updated** | `isa-audit` (hub) | Corrected the standards status (ISA 330/500/520 = exposure drafts, Aug 2026; PTE/PIE amendments issued Sept 2025; ISA 620 amendments Jan 2026; IES 2/3/4/6 revisions effective 1 Jul 2026). Added a routing table to all specialist skills. Bundled the ISA 315 worked example |

## 5. Suggested next additions (not built yet)
1. **ISA for LCE engagement pack**, if ACAR authorises it: a separate standard, and attractive for Cambodian SMEs.
2. **ISRE 2400/2410 reviews and ISRS 4400/4410 (AUP/compilation)**: common non-audit engagements.
3. **IFRS S1/S2 preparer skill**: the reporting counterpart of ISSA 5000.
4. **Audit data analytics (ATT) playbook**: full-population tests on top of `journal-entry-testing`, with awareness of the proposed ISA 500 technology appendix.
5. **Bank and MFI audit pack**: NBC prudential reporting, the long-form report, ECL vs regulatory reserve.
6. **Teaching pack for NUM courses**: case studies per skill, mapped to the IES 2/4 learning outcomes.

## 6. Verify before relying on these skills
Treat the **[verify]** items in each skill as open. In particular:
- ACAR/KICPAA adoption dates for the 2026 ISAs, ISA for LCE and ISSA 5000;
- the PIE designation;
- statutory audit thresholds;
- NBC/SERC rotation and auditor approval;
- the scope of CAFIU reporting;
- the final wording of the ISA 570 (Revised 2024) going concern statements and whether they apply to all entities.
