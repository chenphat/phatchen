---
name: ifrs-smes-3e-fs-excel
description: 'Prepare, review and govern a complete set of IFRS for SMEs Third Edition (2025) or CIFRS for SMEs financial statements as a fully linked Excel workbook built from a trial balance with live formulas (SUMIFS, INDEX/MATCH, IF policy switches, COUNTIF controls): SFP, comprehensive income (single/two statements, function or nature), changes in equity, income and retained earnings option, indirect cash flows, notes, tie-out checks, plus a governance layer (roles and responsibilities, 3E compliance checklist, judgements register, preparer/reviewer/approver sign-off, DRAFT-until-approved gate). Use whenever someone wants to turn a TB into SME financial statements in Excel, build an IFRS for SMEs FS model, review or sign off SME accounts, set up AI-assisted reporting with human review, or teach how the four main statements link, even if they just say SME accounts in Excel or share a trial balance.'
---

# IFRS for SMEs (Third Edition) — trial balance to financial statements in Excel

This skill produces a working Excel model, not a static report. Every figure in the statements is a formula that traces back to a pasted trial balance. Users (often accountants, lecturers and students) can change a policy choice or paste next year's TB and the whole set re-presents itself. That traceability is the point: it is what makes the model auditable and useful in class.

## Roles and responsibilities: AI builds, people are accountable

Work the *Prompt → Review → Govern* way, never *Prompt → Paste → Pray*. Under IFRS for SMEs the financial statements belong to management. Section 3.3 requires management's explicit and unreserved statement of compliance, and Section 32.9 requires disclosure of who authorised the statements for issue and when. Your role is to draft and to check consistency. The **preparer**, an independent **reviewer** and the **approver** are responsible for compliance.

So, when using this skill:
- **Do:** build traceable formulas and run every check. Record each judgement or assumption you made in the Governance register as "AI-proposed". Mark Standard references you have not verified against the official text. Ask for facts you lack (going concern, related parties, valuations, tax computations, subsequent events) rather than inventing them.
- **Don't:** tick checklist or register cells, type names or dates into the sign-off, or describe the output as compliant, final, approved or ready for issue. Those are human attestations, and filling them in would fabricate a record. A green Checks sheet proves internal consistency, not compliance with the Standard.
- **Deliver in DRAFT.** The workbook gates itself: every statement shows a red DRAFT banner until the checks pass, all 31 checklist items are ticked by both preparer and reviewer, the judgements register is cleared, and preparer, reviewer and approver have all signed and dated (the reviewer must be a different person from the preparer).

`references/roles-governance.md` has the RACI, review procedures for each role, the gate logic and the teaching sequence ("Manual first, then AI"). Read it whenever the user asks about review, sign-off, accountability or using AI responsibly.

## What a good result looks like

- A complete set per **Section 3.17**: statement of financial position, statement of comprehensive income (single statement, or a separate income statement plus a statement of comprehensive income), statement of changes in equity, statement of cash flows, and notes. Comparatives are required by Section 3.14. Where Section 3.18 allows it, the **statement of income and retained earnings** may replace the SCI and SOCE.
- The flow is TB → mapping → adjustments → working TB → FS lines → statements → notes → checks, and each step has its own sheet.
- No hard-coded results anywhere downstream of the input sheets. Every input is blue text on a yellow fill, and every cross-sheet link is green.
- A Governance sheet that makes human review visible and stops the statements from looking final before people have reviewed and approved them.
- A Checks sheet where everything reads **OK**: TBs balance, the SFP balances on all three dates, SCF closing cash equals SFP cash, SOCE ties to the TB, expenses by function equal expenses by nature, and the note reconciliations agree.

## Workflow

1. **Get the inputs.** You need a trial balance for the current year (CY), the prior year (PY) and the closing balances of the year before PY, because the opening SFP is needed for the PY cash flow statement. You also need any year-end adjustments. Ask for whatever is missing rather than inventing it. If the user only wants a teaching illustration, use the bundled example data.
2. **Map every account** to a line code, plus an expense *nature* for expense accounts and a *sub-classification* label for the Section 4.11 note. See `references/excel-build-patterns.md` → "Line codes" for the codes and when to add new ones. Map by economic substance, not by the account name.
3. **Write the TB as a CSV** in the template format (`assets/example_tb.csv`, `assets/example_aje.csv`): balances signed debit (+) / credit (−). Use `cy_unadjusted` for the ledger TB and put adjustments in the AJE file.
4. **Build the workbook** with the bundled generator. Don't hand-write a new workbook each time: the script already handles the layout, formulas, policy switches and checks, and it has been tested end to end.
   ```bash
   python scripts/build_smes_fs.py --tb tb.csv --aje aje.csv --out FS.xlsx \
     --entity "ABC Co., Ltd" --currency "USD" --cy 2027 \
     --framework "CIFRS for SMEs (Third Edition)" --tax-rate 0.20 --shares 500000
   ```
   Run it with no `--tb` to get the illustrative example. The script stops with a clear error if a line code or nature isn't recognised. It also prints a Python cross-check of profit, total assets and TB balance.
5. **Recalculate and verify.** openpyxl stores formulas without values, so recalculate in LibreOffice headless or Excel. If the xlsx skill is available, use its `recalc.py`. Then read `Checks!C4` and the key totals, and compare them with the script's Python cross-check. Treat any check that isn't OK as a mapping or data problem to fix at the source: never overwrite a formula to force a tie.
6. **Set the presentation policies** on the Cover sheet (C12:C16) to match what the entity has chosen:
   - expenses by function or by nature (Section 5.11)
   - single statement or two statements (Section 5.2)
   - interest paid as operating or financing (Section 7.14)
   - interest received as operating or investing (Section 7.14)
   - dividends paid as operating or financing (Section 7.16)
   The statements re-caption and re-classify themselves through `IF` formulas.
7. **Complete the judgement content** marked `[complete]` in Notes: entity information, key judgements and estimates, related parties and events after the reporting period. These need facts only the user has.
8. **Hand over for review and governance.** Add any further judgements you made to the Governance register (Source = AI-proposed). Leave the Preparer, Reviewer, Conclusion and sign-off cells empty.
9. **Deliver** the workbook as a DRAFT. Summarise:
   - the headline figures and the model-check status
   - the Governance gate status
   - the assumptions and judgements that need a human conclusion (for example "no PPE disposals", "dividends declared = paid")
   - which Standard references you couldn't verify
   
   Tell the user which role needs to act next.

If the user's situation goes beyond the generator — associates, discontinued operations, hedging, foreign operations with translation reserves, PPE disposals, borrowings in foreign currency — read `references/excel-build-patterns.md` → "Extending the model". Add line codes and rows using the same SUMIFS pattern, and add a matching check for each new roll-forward.

## Workbook map (what the generator builds)

| Sheet | Role | Key formulas |
|---|---|---|
| Cover | Inputs, policy switches (data validation), process map with hyperlinks, overall status | Lists, `=Checks!C4` |
| TB_CY / TB_PY / TB_OPEN | Paste areas for the ledger TBs; flag unmapped accounts | `COUNTIF(COA_Map!A:A,acc)=0` → "NOT MAPPED" |
| COA_Map | Account → line code, nature, sub-classification | `INDEX/MATCH` to FS_Lines, drop-downs |
| AJE | Year-end adjustments, Dr = Cr | `INDEX/MATCH` account lookup |
| WTB | Working TB: opening, PY, CY unadjusted, AJE, CY adjusted | `SUMIFS(TB Dr)−SUMIFS(TB Cr)`; `SUMIFS(AJE)` |
| FS_Lines | Aggregates the WTB by line code for 3 dates | `=Sign*SUMIFS(WTB,code)` |
| SFP | Section 4, current/non-current, 3 columns | `SUMIFS(FS_Lines)`; equity linked from SOCE |
| SCI | Section 5, function/nature switch, OCI, single/two statements | `IF(Cover!C12="Function",…)` |
| SOCE | Section 6, two years | Links to SCI and FS_Lines |
| SIRE | Section 3.18/6.4 option with an eligibility test | `IF(AND(OCI=0, no share issue),…)` |
| SCF + CF_Workings | Section 7 indirect method; roll-forwards by line code | Balancing-figure cash flows; `IF(policy)` placement |
| Notes | Section 8: policies, sub-classifications, revenue, expenses by nature, PPE, intangibles, investment property, impairment allowance, borrowings, provisions, employee benefits, tax reconciliation, equity, leases | `SUMIFS` by sub/nature, links to workings |
| Four_Statements | Teaching sheet: purpose, items, formula and question each statement answers, proved with an example and live | Articulation links |
| Checks | Tie-outs, overall status | `IF(ABS(diff)<tolerance,"OK","ERROR")` |
| Governance | Sign-off (preparer, reviewer, approver), RACI, 31-item 3E compliance checklist with auto-evidence, judgements register, issue gate feeding DRAFT banners, the Cover and the Notes authorisation line | `IF(AND(checks OK, open items = 0, sign-offs = 3, reviewer ≠ preparer),"READY FOR ISSUE","DRAFT - …")` |

## Presentation requirements to respect

Read `references/smes-3e-presentation.md` before changing a statement layout or reviewing someone else's FS. It lists the minimum line items (Sections 4.2 and 5.5), the OCI rules, the SOCE contents, the cash flow classification choices, the notes structure, and what changed in the Third Edition. Points that commonly go wrong:
- Extraordinary items are prohibited (5.10).
- The SIRE option is only available when there are no OCI items, no share issues and no other equity movements (3.18).
- Income tax cash flows are operating unless specifically identified with investing or financing activities (7.17).
- Leases stay under Section 20's operating/finance lease model, because the Third Edition did not adopt IFRS 16. Borrowing costs are expensed (Section 25).
- IFRS for SMEs has not adopted IFRS 18, so the mandatory operating-profit and investing/financing categories from full IFRS do not apply. An "operating profit" subtotal is allowed as an additional line (Section 5.9).

## Teaching use: the four statements

When a user shares or asks about "the four main financial statements" — the infographic style of "assets − liabilities = equity, income − expenses = profit, opening cash + net cash flow = closing cash, opening equity + changes = closing equity" — use the Four_Statements sheet and `references/four-statements-infographic.md`. That reference reviews what such summaries get right and what they leave out under IFRS for SMEs: notes, OCI, comparatives and the SIRE option. It also shows how to prove each formula live in Excel and how the statements articulate.

## Conventions worth keeping

- Font Arial 10. Numbers formatted as `#,##0;(#,##0);"-"`. Years stored as text.
- Colours: blue/yellow for inputs, black for same-sheet formulas, green for cross-sheet links, grey line codes in column A of the statements.
- Every hard-coded input carries a source (TB, valuer, tax computation, or "user-supplied") in its description or a comment.
- Use only Excel 2007-era functions (`SUMIFS`, `COUNTIFS`, `INDEX/MATCH`, `SUMPRODUCT`, `IFERROR`) so the file recalculates in Excel, LibreOffice and Google Sheets. Avoid `XLOOKUP`, `FILTER`, `LET` and dynamic arrays.
- A circular reference is a design error. If an adjustment depends on profit (statutory reserve, bonus, tax), hard-code it in AJE with its computation in the description, and add a check that recomputes it.
