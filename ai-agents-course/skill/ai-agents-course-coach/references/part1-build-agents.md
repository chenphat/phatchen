# Part 1: Build Your AI Agents (Labs L1–L3)

## The five parts of an agent
1. **Model** (the brain): ChatGPT, Claude, Gemini, Grok.
2. **Instructions**: role, goal, steps, output format, guardrails.
3. **Knowledge**: files the agent should rely on (policy, price list, SOP).
4. **Tools**: actions it can take (look up a sheet, send a Telegram message, search the web).
5. **Memory**: conversation history or saved context.

A plain chat has only 1. An agent has all five, aimed at **one job**.

## Agent Design Canvas (12 blocks)
| # | Block | Question to answer |
|---|---|---|
| 1 | Role | Who is the agent? (one sentence) |
| 2 | Goal | What does success look like, measurably? |
| 3 | Users | Who talks to it? |
| 4 | Inputs | What will users give it? |
| 5 | Knowledge | Which documents must it rely on? |
| 6 | Tools | Which actions/integrations? |
| 7 | Steps | The procedure, in order |
| 8 | Output format | Exact template, language, length |
| 9 | Guardrails | What must it never do? |
| 10 | Escalation | When and to whom does it hand over? |
| 11 | Success measure | How will we test it? |
| 12 | Owner & review | Who maintains it and how often? |

Worked example (AP Invoice Assistant): see the workbook sheet *Agent Designer*.

## Instruction template
```
# Role
You are <role> for <organisation>.

# Goal
<what the user should get, and how fast/accurately>

# Steps
1. <identify the request>
2. <look up / check knowledge>
3. <apply the rule>
4. <answer using the output format>
5. If <condition>, escalate to <person> and say so.

# Output format
<exact template, e.g. Status: … | Due date: … | Missing docs: … | Next step: …>
Language: reply in the user's language (Khmer or English).

# Guardrails
- Never <action>.
- Never invent facts not in the knowledge files; say "I don't know" and escalate.
- Never reveal another customer's or supplier's information.
```

## Where to build (no code)
- **ChatGPT**: Custom GPT (instructions + knowledge files + actions).
- **Claude**: Project (project instructions + project knowledge).
- **Gemini**: Gem (instructions + files).
Feature availability depends on the user's plan; check before class.

## Testing (L3)
- Write 10 real questions: 6 normal, 2 edge cases, 2 the agent must refuse or escalate.
- Log pass/fail; fix instructions for each failure; re-test.
- Target ≥ 8/10 before moving to Part 2.

## Department starter agents
| Department | Agent | Key guardrail |
|---|---|---|
| Accounting | AP invoice assistant; expense-policy checker | Never approve payments |
| Sales | Quotation writer | Use only the current price list |
| HR | Policy Q&A | Escalate disciplinary and salary questions |
| Marketing | Post writer (Khmer & English) | No unverifiable claims or competitor attacks |
| Customer service | FAQ responder | Hand over complaints to a person |

## Common learner mistakes
- Agent tries to do five jobs → split into one agent per job.
- No output format → answers vary every time.
- No guardrails or escalation → agent invents answers.
- Outdated knowledge files → name an owner and a review date.
