# Part 4: AI Team (Labs L10–L12)

## Why
Different models have different strengths and make different mistakes. Running several on one task and comparing reduces single-model error and gives a second opinion on important decisions.

## Three patterns
| Pattern | How | Use for | Cost |
|---|---|---|---|
| Fan-out & compare | Same prompt to ChatGPT, Claude, Gemini, Grok in parallel; show side by side | Research, second opinions | ~4× one model |
| Specialist roles | Researcher → writer → checker → editor, each step a (possibly different) model | Reports, proposals, content | ~1–2× |
| Debate & judge | Models answer, critique each other, judge decides with reasons | Decisions, risk reviews | Highest |

## L10: Fan-out in n8n
1. Trigger (Telegram message or manual) with the task text.
2. Branch to four model nodes in parallel: OpenAI (ChatGPT models), Anthropic (Claude), Google Gemini, and xAI Grok (use its node if available in the user's n8n version, otherwise an HTTP Request node to xAI's OpenAI-compatible API). Each needs its own API key credential.
3. Give each the same system prompt and task.
4. **Merge** node collects the four outputs.

## L11: Judge prompt
```
You are the lead analyst. Four assistants answered the same task.
TASK: {{task}}
ANSWERS: A) {{chatgpt}} B) {{claude}} C) {{gemini}} D) {{grok}}
1. Score each answer 1–5 on accuracy, evidence, practicality. Show a table.
2. Note any factual disagreement and which answer is better supported.
3. Write one final recommendation (max 150 words) combining the best points.
4. List open questions a human must verify.
```
Send the score table and recommendation to Telegram.

## L12: Cost and policy
- Use the workbook sheet *AI Team Cost*: tasks/day × working days × (input tokens × input price + output tokens × output price) ÷ 1,000,000, per model, plus the judge.
- Prices in the workbook are placeholders. Fill in each vendor's current pricing page and record the date. Do not quote prices from memory.
- Break-even hours = monthly cost ÷ staff cost per hour.

1-page AI use policy checklist:
- [ ] Named owner for each API key, with a monthly spending limit set in each vendor console
- [ ] What data may be sent (public/internal) and what may not (customer personal data, payroll, bank details) without approval
- [ ] Human approval before publishing or sending to customers
- [ ] Monthly review of a sample of conversations and outputs
- [ ] What to do if a key leaks (revoke, rotate, report)

## Common mistakes
- Using four models for trivial tasks — reserve the team for decisions that matter.
- Judge sees model names and favours one — label answers A–D.
- No spending limits — set them in each vendor's console before the lab.
