# Roles, responsibilities and governance — AI-assisted IFRS for SMEs reporting

The principle: **AI builds the model; people are responsible for getting it right.** The working pattern is *Prompt → Review → Govern*, not *Prompt → Paste → Pray*. Under IFRS for SMEs the financial statements are management's. Section 3.3 requires an explicit and unreserved statement of compliance, and Section 32.9 requires disclosure of who authorised the statements for issue and when. Neither can be delegated to a tool.

## Contents
1. Role boundaries (RACI)
2. What the AI must and must not do
3. Review procedures by role
4. The Governance sheet and the issue gate
5. Handling AI-generated Standard references
6. Teaching use ("Manual first, then AI")

## 1. Role boundaries (RACI)
| Activity | AI assistant | Preparer | Reviewer | Approver | Auditor |
|---|---|---|---|---|---|
| Extract the TB from the ledger, confirm completeness | – | **R/A** | C | I | I |
| Propose the mapping (line, nature, sub-classification) | R | **A** | C | – | I |
| Build the workbook, formulas and checks | R | **A** | C | – | I |
| Year-end adjustments and their support | drafts | **R/A** | C | I | I |
| Accounting policy choices (5.11, 7.14–7.16, 17 revaluation, 16 fair value) | proposes options | R | C | **A** | I |
| Judgements and estimates (8.6–8.7) | lists in register | R | C | **A** | I |
| 3E compliance checklist | auto-evidence only | R (Preparer column) | **R (Reviewer column)** | A | I |
| Compliance statement (3.3) and authorisation for issue (32.9) | never | C | C | **R/A** | I |
| Audit opinion | never | – | – | I | **R/A** (independent) |

R = responsible, A = accountable, C = consulted, I = informed. An auditor must not prepare or approve the client's statements; doing so would compromise their independence.

## 2. What the AI must and must not do
**Must:**
- Show every figure as a traceable formula and run the 28 model checks. Report the results faithfully, including failures.
- Put every judgement or assumption it made into the register with Source = "AI-proposed". Examples: mapping choices, "no disposals", "dividends paid = declared", classification policies, fair value assumptions.
- Flag Standard citations it has not verified against the official text. The checklist's "AI governance" row exists for this.
- Ask for facts it does not have instead of inventing them: going concern evidence, related parties, subsequent events, valuations, tax computations.
- Leave the workbook in **DRAFT** state.

**Must not:**
- Tick Preparer or Reviewer cells, mark register items "Accepted", or enter names or dates in the sign-off. These are human attestations. Filling them in would be fabricating a record.
- State or imply that the financial statements comply with the Standard, or that they are "final", "approved" or "ready for issue".
- Force a check to pass by overwriting a formula or plugging a figure.
- Describe its own output as reviewed. A green Checks sheet proves internal consistency, not compliance.

## 3. Review procedures by role
**Preparer** — before ticking "Done":
- Agree the TB pastes to the general ledger, including control totals and account count.
- Resolve every NOT MAPPED flag. Confirm natures and sub-classifications by substance.
- Support each AJE with evidence: valuer report, tax computation, aged receivables, register.
- Complete the `[complete]` notes. Confirm the Cover policies are the entity's own and match the prior year.
- Record the evidence reference in the checklist comment column.

**Reviewer** (independent of the preparer — the gate blocks the same name):
- Re-perform or spot-check key roll-forwards (PPE, tax, borrowings). Scan for unusual mapping.
- Read every statement against `smes-3e-presentation.md`, especially the minimum line items, OCI and the SIRE eligibility test.
- Verify each Section citation and each Third Edition statement against the official Standard. Change any wrong wording at the source (script or notes), not only in the output.
- Challenge each register item. Mark it "Accepted", or "Revise" with a comment. Raise "Query" in the checklist when something is unresolved.

**Approver** (directors or management):
- Read the statements and notes as a whole. Consider going concern and subsequent events up to the authorisation date.
- Accept responsibility for the compliance statement. Sign with the date. The Notes authorisation line fills in from this sign-off.

## 4. The Governance sheet and the issue gate
- **Sign-off (rows 7–9).** Prepared / Reviewed / Approved, each with a name and date. C10 tests that the reviewer is not the preparer.
- **A. RACI** (as above).
- **B. 3E compliance checklist**, 31 items by Section. For each item:
  - *Auto evidence* is `OK`/`CHECK` from the Checks sheet where a check exists, otherwise `Manual`.
  - *Preparer* is Done / N/A / Open; *Reviewer* is Agreed / Query / N/A.
  - *Complete?* is Yes only when the evidence is not CHECK and both humans have signed off.
- **C. Judgements register**, pre-populated with the model's AI-proposed assumptions plus spare rows. An item is cleared when it has an owner and the conclusion is "Accepted".
- **Gate (C4):**
  ```
  READY FOR ISSUE only if: Checks = ALL CHECKS OK  AND  0 checklist items open
                     AND 0 judgements not cleared  AND  3 names + 3 dates
                     AND reviewer ≠ preparer
  ```
  Otherwise it shows "DRAFT – …" with the reasons and counts. The gate feeds Cover C25, a red DRAFT banner on the SFP, SCI, SOCE, SCF, SIRE and Notes, and the Notes authorisation sentence.

## 5. Handling AI-generated Standard references
- Treat Section numbers and Third Edition change descriptions produced by the AI as **drafts**. Sections 3–8 paragraph references are well established, but newer Third Edition details (e.g. Section 7 supplier finance disclosures, Section 11/12 restructuring, Section 23 disclosures) must be checked against the IASB text, or the CIFRS for SMEs text adopted locally.
- When a reviewer finds an error, fix it in the generator or reference file so it doesn't recur. Then note the correction in the register.

## 6. Teaching use ("Manual first, then AI")
- **Stage 1 (manual):** students build one articulation by hand (SFP → SOCE → SCF) from a small TB.
- **Stage 2 (AI-assisted):** students receive the generated workbook, act as Reviewer, and complete the checklist and register with evidence references.
- **Stage 3 (govern):** a classmate acts as Approver and must refuse to sign while any item is open. The gate makes "Prompt → Paste → Pray" visible: the statements stay DRAFT until judgement has been exercised.
- **Assessment idea:** plant errors (a wrong nature, an OCI item mapped to P&L, interest paid in the wrong section). Grade on whether the reviewer catches them and on the quality of the comments, not on whether the checks turn green.
