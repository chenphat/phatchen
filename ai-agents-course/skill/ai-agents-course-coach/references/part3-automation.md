# Part 3: AI Automation (Labs L7–L9)

Every workflow = **Trigger → Process → Action**. Triggers: schedule, new message, new row, webhook, new file.

## Auto Post (L7)
Workflow: Schedule (08:00) → read next topic from Google Sheets → AI writes post (Khmer & English, hashtags) → send draft to approver in Telegram with Approve/Reject buttons (inline keyboard) or a "reply YES" check → on approval publish → mark row as posted.

Destinations and rules:
- **Facebook Page**: Graph API with a Meta app and Page access token that has publishing permission. Pages only, not personal profiles or groups.
- **TikTok**: Content Posting API after app review (unaudited apps post privately only), or an approved scheduler such as Buffer or Make's TikTok modules where available.
- **Telegram channel**: bot as admin. **Telegram bot broadcast**: only to users who started the bot; keep within rate limits.

## Auto Collect (L8)
Workflow: trigger on new message (bot in Telegram group, own Facebook Page comments/messages via webhook, or a Google Form) → AI classifies (order / question / complaint / other) and extracts fields (name, phone, item, quantity) as JSON → Google Sheets append row → optional reply or alert.

Rules:
- Collect from sources you own or are admin of. Do not scrape Facebook Groups or other people's pages (Meta removed the Groups API in 2024; scraping breaks its terms).
- Tell members/customers that messages are recorded and why.
- Keep personal data in approved tools only; restrict sheet sharing.

Extraction prompt pattern:
```
Classify the message as one of: order, question, complaint, other.
Extract: customer_name, phone, item, quantity. Use null if missing. Do not guess.
Return only JSON: {"category":"","customer_name":"","phone":"","item":"","quantity":null}
```

## Auto Report (L9)
Workflow: Schedule (18:00) → read the sales sheet → **calculate totals with formulas or a Code/Summarize node** → AI writes commentary and 3 actions from those numbers → Send Message to manager group.

The workbook sheet *Auto Report* shows the pattern: SUMIFS by branch and product, gross-margin %, a low-margin flag against a threshold, and a Telegram message text built from formulas. Lab check: the bot's totals must equal the workbook.

Commentary prompt pattern:
```
You are a finance assistant. Using ONLY the figures below, write a 5-line daily report
in Khmer and English: headline, best performer, any branch below the margin target,
one risk, three actions. Do not recalculate or invent numbers.
FIGURES: {{json}}
```

Accounting links for teaching: revenue, COGS, gross profit, gross margin %, variance vs target, AP aging buckets (0–30, 31–60, 61–90, 90+).

## Automation Map columns
Type · Workflow · Trigger · Source · AI step · Destination · Tool · Schedule · Platform rule. Ten examples are in the workbook.

## Common mistakes
- Publishing without approval.
- Letting the AI do arithmetic.
- Hard-coding tokens inside nodes or sheets instead of credentials.
- No error path: add an error workflow that alerts the owner in Telegram.
