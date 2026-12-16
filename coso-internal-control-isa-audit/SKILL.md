---
name: coso-internal-control-isa-audit
description: Use the COSO Internal Control Integrated Framework (2013) - 3 objectives, 5 components, 17 principles, points of focus and the COSO cube - as the auditor's lens for understanding and evaluating an entity's system of internal control in an ISA audit. Maps COSO to ISA 315 (Revised 2019) components (indirect vs direct controls), ISA 240 (Revised) fraud, ISA 250, ISA 260/265, ISA 330 reliance, ISA 402, ISA 600 (Revised) group-wide controls and ISA 610 internal audit, and includes entity-level control questionnaires by principle, evidence and walkthrough steps, deficiency evaluation and communication, plus COSO fraud risk, ERM, sustainability (ICSR) and 2026 generative AI guidance and Cambodian red flags. Use whenever the user mentions COSO, the COSO cube, the 17 principles, control environment, tone at the top, entity-level controls, risk assessment process, monitoring activities, information and communication, evaluating internal control in an audit, or teaching COSO with ISA, even if they don't name both.
---

# COSO 2013 as the auditor's lens in an ISA audit

The ISAs do not require a particular control framework. ISA 315 (Revised 2019) defines its **own five components** of the system of internal control, and in practice most auditors use **COSO 2013** to structure their understanding and evaluation. This skill does three things:
1. Maps COSO to the ISA requirements, so that every COSO-based procedure meets a specific ISA paragraph.
2. Gives principle-by-principle procedures and evidence for entity-level controls (ELCs).
3. Turns the findings into risk assessment, reliance decisions and deficiency communication.

**Who does what:**
- **Management** designs and operates internal control. That side (writing a COSO framework, RCMs, policies) belongs to `internal-control-framework-design` / `internal-controls-sox`.
- **The auditor** obtains an understanding and evaluates it. That is this skill.
- If the auditor **designs** controls for an audit client, that is a non-assurance service with self-review and management-responsibility threats (IESBA Code S.600/606). It is prohibited for PIEs where it creates a self-review threat.

## 1. The COSO cube, read through an audit lens

| Cube dimension | COSO content | What it means for the ISA auditor |
|---|---|---|
| **Objectives** (top) | Operations · Reporting · Compliance | The FS audit is concerned mainly with **external financial reporting** objectives. Operations and compliance controls matter **only** if they affect the FS: laws with a direct effect (ISA 250 category (a)), controls over data the auditor uses (for example production records feeding inventory), or fraud prevention. Do not scope in every operational control |
| **Components** (front) | Control environment · Risk assessment · Control activities · Information & communication · Monitoring activities | These map to the five ISA 315 components (section 2). An effective system needs all five components **present and functioning, and operating together** |
| **Entity structure** (side) | Entity · Division · Operating unit · Function | Entity-level controls (pervasive, FS-level RMM) versus process or transaction-level controls (assertion-level). Divisions and units link to **ISA 600 (Revised)** group-wide controls and component scoping. Functions (shared services, outsourced payroll or IT) link to **ISA 402** service organisations |

## 2. COSO ↔ ISA 315 (Revised 2019) mapping

| COSO component (principles) | ISA 315 component | ISA requirement to meet | Nature of controls |
|---|---|---|---|
| **Control environment** (P1–5) | Control environment | Understand it, and **evaluate** whether management, with TCWG oversight, has created a culture of honesty and ethical behaviour, whether the CE provides an appropriate foundation, and whether deficiencies undermine the other components | **Indirect.** Mainly affects FS-level RMM and fraud risk |
| **Risk assessment** (P6–9) | The entity's risk assessment process | Understand the process for identifying and responding to **business risks relevant to financial reporting**. Evaluate whether it is appropriate to the entity's nature and complexity. If the auditor identifies risks that management missed, consider why (a possible deficiency) | Indirect |
| **Control activities** (P10–12) | Control activities | **Identify** the controls that address the RMM: controls over significant risks, **journal entries**, controls whose OE the auditor plans to test, and others judged appropriate. Identify the IT applications and **general IT controls** (P11). **Evaluate the design and determine the implementation (D&I)** | **Direct.** Assertion-level |
| **Information & communication** (P13–15) | Information system and communication relevant to the preparation of the FS | Understand the flows of significant classes of transactions, the records, the financial reporting process (including **non-standard JEs** and estimates), and how roles and significant matters are communicated. Evaluate whether this supports the preparation of the FS | Direct (information processing) and indirect (communication) |
| **Monitoring activities** (P16–17) | The entity's process to monitor the system of internal control | Understand ongoing and separate evaluations, **internal audit** (its nature, responsibilities and activities), the sources of information used, and how deficiencies are remediated | Indirect |

**Where COSO and the ISAs differ:**
- COSO evaluates the effectiveness of the **whole system across all three objectives**. The ISA auditor evaluates only what is **relevant to the FS audit** and does **not** give an opinion on internal control. An integrated ICFR opinion would be a separate engagement, for example under ISAE 3000 or SOX/PCAOB in other jurisdictions.
- ISA 315 requires the auditor to **understand** every component, but **D&I evaluation** is only required for the controls identified in the control activities component (and for the CE, risk assessment and monitoring evaluations described above). Testing **operating effectiveness** is a separate ISA 330 decision.
- COSO's "major deficiency" (a component or principle not present and functioning) is a management assessment concept. The auditor classifies deficiencies under **ISA 265**: a deficiency or a **significant deficiency**.

## 3. Workflow

### Step 1 – Plan the understanding (ISA 300 / 315)
Decide the scope from the cube: the reporting objective, the entity structure (entity, divisions, functions, service organisations), and the IT environment. Plan who performs the ELC work. It needs experienced staff, and the EP's involvement for CE judgments (ISA 220 (Revised)).

### Step 2 – Entity-level controls by principle (P1–9, P13–17)
Use `references/coso-17-principles-audit-procedures.md`. For each principle, record:
- the client's controls (the points of focus as prompts);
- the procedures (enquiry **plus** at least one of inspection or observation, because enquiry alone is not enough for an evaluation);
- the evidence;
- the evaluation (present? functioning?);
- the effect on the RMM.

### Step 3 – Process-level controls (P10–12) through walkthroughs
For each significant class of transactions (revenue, purchases, payroll, inventory, treasury, the financial close), follow one transaction from initiation to the GL and the FS. Identify the controls that the ISA requires to be identified, evaluate D&I, and record the ITGCs per IT application. Use `controls-understanding-walkthroughs` and `it-controls-itgc-service-orgs` for detailed templates.

### Step 4 – Evaluate the components together, and conclude
- Does the **control environment** provide an appropriate foundation? Weaknesses here (for example a dominant owner overriding controls, no TCWG oversight) are usually **FS-level** risks with **pervasive** effects. Respond with overall responses under ISA 330.5 (more experienced staff, unpredictability, more substantive work at the period end) and the ISA 240 management-override procedures.
- Are the **risk assessment** and **monitoring** processes appropriate to the entity's size? In small Cambodian owner-managed entities, informal processes can be appropriate if they work. Document the reasoning rather than marking "not applicable".
- Use the **COSO "operating together"** test as a stand-back. For example, strong control activities fail if information is unreliable (P13) or if management overrides them (P1, P5).

### Step 5 – Link to the risk assessment and reliance (ISA 315 / 330)
- Control risk is assessed at maximum unless the auditor **plans to test operating effectiveness**.
- Plan to test only where reliance is efficient or substantive work alone is not enough (high-volume automated processing). See `tests-of-controls-deficiencies`.
- Indirect-control deficiencies (CE, RA, monitoring) can undermine reliance on direct controls. Consider this before relying.

### Step 6 – Deficiencies (ISA 265) and communication (ISA 260)
1. List the deficiencies by COSO principle, with the ISA reference.
2. Evaluate severity, considering the likelihood and magnitude of misstatement, susceptibility to fraud, subjectivity, the effect of compensating controls, the interaction with other deficiencies, and **CE / override** factors.
3. **Significant deficiencies** go **in writing** to TCWG on a timely basis. Other deficiencies go to management (the management letter).
4. Indicators of a significant deficiency: evidence of ineffective CE (for example fraud by senior management, or no oversight of significant related-party transactions), no risk assessment process where one would be expected, ineffective monitoring of significant risks, prior communicated deficiencies not remediated, or a material misstatement detected by the auditor that the controls did not prevent or detect.

## 4. Linked COSO guidance

| Guidance | Use in the audit | Notes |
|---|---|---|
| COSO Internal Control – Integrated Framework (2013) | The main lens | 5 components, 17 principles, 77 points of focus |
| **COSO Fraud Risk Management Guide** (2nd ed., 2023) | Deepens P8. Supports the ISA 240 (Revised) fraud lens: fraud risk governance, assessment, preventive and detective controls, investigation, monitoring. Data analytics | Ask whether the client has a fraud risk assessment and a whistleblowing channel, and test their use |
| COSO **Enterprise Risk Management** (2017) | 5 components and 20 principles linking strategy and performance. Helps understand business risk under ISA 315 | Not an internal control framework for ISA purposes |
| COSO **Achieving Effective Internal Control over Sustainability Reporting (ICSR)** (2023) | Applies the 17 principles to sustainability information | Use with `issa-5000-sustainability-assurance` |
| **COSO *Achieving Effective Internal Control over Generative AI*** (23 Feb 2026) | Applies the **17 principles** to GenAI used in financial reporting. It uses a capability taxonomy (ingestion, transformation, posting, orchestration, judgement, monitoring, regulatory intelligence, human–AI interaction), a 6-step roadmap (govern → inventory → assess → design → implement → monitor) and an audit-ready control mapping | **Guidance, not a revision of COSO 2013.** In the audit: treat GenAI tools as IT applications under ISA 315 (risks arising from IT, P11), evaluate the reliability of AI-produced information (P13, ISA 500), and look for contemporaneous evidence that AI-influenced judgements and journal entries were reviewed and challenged (P10, ISA 240 JE testing, ISA 540 estimates) |
| Other COSO guidance (smaller public companies, IT) | Proportionate application, technology controls | No formal revision of the 2013 framework had been issued as at Dec 2026 |

## 5. Cambodian red flags by component

| Component | Red flags common in Cambodian entities |
|---|---|
| Control environment | Owner or GM dominance with no board or audit committee. Family members in finance roles. Codes of conduct without enforcement. Cash payments to "facilitators" (also an AML/NOCLAR concern). Low accounting competence for CIFRS |
| Risk assessment | No formal process. Tax-driven accounting. Changes not assessed (lost buyers, new regulations such as the Law on Taxation 2023, IFRS 18, CIFRS for SMEs 3rd edition) |
| Control activities | No segregation of duties in small finance teams. Shared passwords. Manual Excel inventory and costing. Approvals not evidenced. USD/KHR cash handling |
| Information & communication | Several ledgers (a "tax set" and a "management set"). Reports from systems without controls. Weak communication with a foreign parent |
| Monitoring | No internal audit. Parent IA visits rare and findings not remediated. Bank reconciliations reviewed late. NBC/GDT findings not tracked |

## 6. Outputs
- **ELC evaluation working paper:** `assets/coso-elc-evaluation-template.md` (17 principles mapped to ISA paragraphs, evidence, conclusion, RMM link, deficiency reference).
- **Component conclusion memo:** for each of the 5 components: understanding, evaluation, effect on the RMM and the audit approach, deficiencies.
- **Deficiency log:** # | COSO principle | ISA ref | Condition | Cause | Effect / potential misstatement | Compensating controls | Severity (deficiency or significant deficiency) | Communicated to / date | Management response.
- **Teaching use (NUM courses):** use the cube from the image as the opener. Ask students to map each principle to an ISA 315 paragraph and to one Cambodian red flag, and then classify a deficiency under ISA 265.

## Related skills
`isa-315-risk-assessment`, `controls-understanding-walkthroughs`, `tests-of-controls-deficiencies`, `it-controls-itgc-service-orgs`, `internal-control-framework-design` (management side), `related-parties-laws-noclar`, `isa-600-group-audits`, `audit-completion-evaluation`, `isa-audit` (the hub, with the Cambodian overlay).
