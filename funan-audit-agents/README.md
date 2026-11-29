# Funan Audit Team: AI Agents for Auditors

Five AI audit agents arranged like a real audit firm: **Partner → Manager → Senior → Associate → Audit Trainee**. Work flows **down by delegation** and **up by review**. Every output is labelled *AI draft* and must be approved by the human holding that role. The AI never signs an opinion.

## Architecture

```mermaid
flowchart TB
    U([Auditor request]) --> R{Router<br/>funan-audit-team skill}
    R -->|acceptance, materiality, opinion| P
    R -->|plan, risk, comms| M
    R -->|programmes, lead schedules, SUM| S
    R -->|testing, sampling| A
    R -->|PBC, vouching, casting| T

    P[Partner agent<br/>final review · judgements · opinion recommendation]
    M[Manager agent<br/>plan · materiality · risk · file review]
    S[Senior agent<br/>fieldwork lead · procedures · staff review]
    A[Associate agent<br/>substantive & controls testing]
    T[Trainee agent<br/>PBC · vouching · confirmations · indexing]

    P -. delegates .-> M -. delegates .-> S -. delegates .-> A -. delegates .-> T
    T == reviewed by ==> A == reviewed by ==> S == reviewed by ==> M == reviewed by ==> P
    P == recommendation ==> H([Human engagement partner signs])

    X[[Escalation triggers:<br/>fraud · going concern · scope limit ·<br/>independence · material misstatement]] -.-> P
```

| Level | Drafts | Reviews | Escalates to |
|---|---|---|---|
| Partner | Review memo, opinion recommendation, KAMs | Manager | Human partner / EQR |
| Manager | Strategy, materiality, risk register, letters, draft report | Senior | Partner |
| Senior | Understanding, programmes, lead schedules, SUM | Associate, Trainee | Manager |
| Associate | Analytics, tests of details, sampling, controls tests | Trainee | Senior |
| Trainee | PBC, casting, vouching, bank rec checks, confirmations | none | Associate |

## What's included

| Path | Use it in |
|---|---|
| `funan-audit-team.skill` | **Claude.ai**: Settings → Capabilities → Skills → upload. One skill that routes each request to the right level and runs the review chain. |
| `skill/funan-audit-team/` | Skill source: `SKILL.md`, `roles/*.md`, `references/workflow.md` (phases, sign-off matrix, materiality, assertion matrix), `references/templates.md` |
| `skill/funan-audit-team/roles/*.md` | **ChatGPT Custom GPT / Claude Project / Gemini Gem**: paste one file as the instructions to make a standalone agent per role |
| `claude-code-agents/funan-*.md` | **Claude Code**: copy into `.claude/agents/` to get five subagents; the main session acts as the router |
| n8n / Telegram | Build the course's Part 4 "AI Team" workflow with one AI Agent node per role file, chained Trainee → Associate → Senior → Manager → Partner |

## Example requests

- "Act as the Funan Manager: propose materiality for a trading company, PBT USD 420,000, revenue USD 9.6m."
- "Trainee: build a PBC list for a December year-end audit of a garment manufacturer."
- "Associate: here is the receivables listing (CSV). Select an MUS sample and draft the working paper. Then Senior review it."
- "Run the full chain on this going-concern assessment."

## Standards basis

ISA (adopted in Cambodia as CISA), IESBA Code, ISQM 1/2, CIFRS / CIFRS for SMEs. Cambodian bodies referenced: ACAR, KICPAA, GDT. Materiality percentages are common firm-practice ranges, not requirements of ISA 320. Confirm current local rules and your firm's methodology before use.

## Data protection

Mask client names, tax IDs and bank details before uploading to any AI service unless your firm's policy and the client's agreement allow it.
