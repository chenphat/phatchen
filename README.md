# Audit & assurance skills: ISA, ISQM, IESBA, IES (Cambodia)

Claude skills for auditors, accountants and finance professionals. Each one follows the latest IAASB, IESBA and IFAC education pronouncements and the Cambodian regulatory framework (ACAR, KICPAA, CIFRS, NBC, SERC, GDT, CAFIU).

| Skill | Purpose | Install file |
|---|---|---|
| `isa-audit` | Hub: version discipline, Cambodian overlay, firm (ISQM/IESBA/IES) and engagement workflow, routing to the specialist skills, ISA 315 worked example | `dist/isa-audit.skill` |
| `isa-540-accounting-estimates` | ISA 540 (Revised) estimates, bias, management's and auditor's experts (ISA 500/620) | `dist/isa-540-accounting-estimates.skill` |
| `isa-600-group-audits` | ISA 600 (Revised) risk-based group scoping, component auditors | `dist/isa-600-group-audits.skill` |
| `related-parties-laws-noclar` | ISA 550, ISA 250, IESBA NOCLAR, AML/CAFIU | `dist/related-parties-laws-noclar.skill` |
| `audit-completion-evaluation` | ISA 450/520/560/580/260, stand-back, EQR timing, file assembly | `dist/audit-completion-evaluation.skill` |
| `auditor-reporting-isa-700-series` | Opinion, KAMs, modifications, GC reporting (incl. 2026 changes) | `dist/auditor-reporting-isa-700-series.skill` |
| `coso-internal-control-isa-audit` | COSO 2013 (cube, 5 components, 17 principles) mapped to ISA 315/240/265/330/610, ELC working paper | `dist/coso-internal-control-isa-audit.skill` |
| `issa-5000-sustainability-assurance` | ISSA 5000 limited/reasonable assurance, IESSA, GHG | `dist/issa-5000-sustainability-assurance.skill` |

Also included: `docs/skills-gap-analysis.md` (a review of the "10 Claude Skills for Controllers" against this library) and `workpapers/ISA315-risk-assessment-workpaper.md` (an illustrative working paper).

**Install:** upload a `.skill` file under Claude Settings → Capabilities → Skills (rename it to `.zip` if required), or copy the skill folder into `~/.claude/skills/`.

Items marked **[verify]** must be checked against the current IAASB, IESBA, IFAC, ACAR and KICPAA sources before you rely on them.
