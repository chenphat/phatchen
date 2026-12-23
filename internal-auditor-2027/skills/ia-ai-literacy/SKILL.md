---
name: ia-ai-literacy
description: AI literacy for internal and IT auditors (skill 10, CIA and CISA). Use when an auditor wants to use generative AI safely in audit work (prompting, summarising, drafting, analytics), validate AI output, write an internal audit AI-use policy, or audit an organisation's AI systems and AI governance (inventory, risk, model validation, bias, data, explainability, monitoring) against the NIST AI RMF, ISO/IEC 42001 or the IIA AI Auditing Framework. Works in Khmer or English.
---

# 10 AI Literacy (BOTH: CIA + CISA)

Two jobs: **audit with AI** (use it responsibly to work faster) and **audit of AI** (give assurance on the organisation's AI use).

## Part A: Auditing *with* AI
### Good uses
Planning research, drafting risk and control matrices, summarising policies and minutes, writing test scripts for analytics, first drafts of findings, translating Khmer ↔ English, generating interview questions.

### Rules
1. **Confidentiality:** only use tools approved by the organisation; mask names, IDs and account numbers unless policy allows.
2. **Verify everything:** AI can produce confident errors and invented citations. Check facts, numbers and standard references against the source.
3. **Numbers from data:** use AI to write the formula or code, then run it on the real data; never accept AI-calculated totals unchecked.
4. **Document:** note in the working paper where AI was used, for what, and how the output was verified.
5. **Judgement stays human:** ratings, conclusions and opinions are the auditor's.

### Prompt pattern for audit tasks
```
Role: You are an internal auditor reviewing [process].
Context: [policy extract / data description], masked.
Task: [identify risks / draft test steps / summarise].
Constraints: cite only the text provided; say "not stated" if unknown.
Output: [table with columns ...].
```

## Part B: Auditing AI
### Frameworks
- **NIST AI Risk Management Framework 1.0 (2023):** Govern, Map, Measure, Manage
- **ISO/IEC 42001:2023:** AI management system
- **IIA AI Auditing Framework:** check the IIA website for the current version
- **EU AI Act:** risk-based obligations; relevant where the organisation operates in or serves the EU

### Audit programme
| Area | Tests |
|---|---|
| Governance | AI policy, accountable owner, approval process, board oversight, AI inventory complete |
| Use-case risk | Risk classification per use case; high-impact uses (credit, hiring, pricing) reviewed |
| Data | Source, quality, consent/lawful basis, personal data minimisation, data lineage |
| Model | Validation before use, performance metrics, bias/fairness testing, explainability appropriate to impact |
| Security | Prompt injection, data leakage, access to models and API keys, third-party model terms |
| Operations | Human oversight, monitoring for drift, incident handling, change control |
| Third parties | Vendor AI clauses, data use by vendors, exit plans |

### Key questions for management
What AI do we use (including staff using public chatbots)? Who approved it? What decisions does it make or influence? How do we know it is accurate and fair? What happens when it fails?

## Quality checks
- [ ] AI use in the audit documented and verified
- [ ] No confidential data in unapproved tools
- [ ] AI inventory tested for completeness (e.g. against expense, IT and procurement records)
- [ ] Findings expressed as business risk (wrong decisions, discrimination, data breach, regulatory)

## Learning path
Emerging in both CIA and CISA syllabi. Practise: write a 1-page AI-use policy for an internal audit team; audit a sample chatbot use case with the table above.
