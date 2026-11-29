# Part 2: AI Agent for Telegram (Labs L4–L6)

## Choose the Telegram object
| Object | Best for | Automation notes |
|---|---|---|
| Account | Personal chats | Automating a personal account (userbot via client API) risks restriction; avoid for bulk messaging. Teach bots instead. |
| Bot | 1-to-1 service, commands, notifications | Official Bot API. Can message only users who pressed Start. |
| Group | Team or customer discussion | Add the bot as a member. With privacy mode on it sees only /commands and @mentions; turn privacy off (BotFather → /setprivacy) only if it must read all messages, and tell members. |
| Channel | One-way announcements | Bot must be an admin with permission to post. |

## L4: Create a bot
1. Open **@BotFather** → `/newbot`.
2. Give a display name, then a username ending in `bot`.
3. BotFather returns a **token**. Store it in a password manager or directly in the automation tool's credential store. Never paste it into chats, slides, screenshots or sheets. If exposed, use `/revoke` in BotFather.
4. Optional: `/setdescription`, `/setuserpic`, `/setcommands` (e.g. `help - how to use`, `report - today's report`).

## L5: Connect AI (n8n)
1. Create a Telegram credential with the token.
2. **Telegram Trigger** node — updates: message.
3. **AI Agent** node — paste the Part 1 instructions as the system message; attach a chat model (OpenAI, Anthropic, Google Gemini, or other available model node) with its own credential; optional memory node keyed on the chat ID so each user has separate history.
4. **Telegram → Send Message** node — Chat ID from the trigger's `message.chat.id`; text from the agent's output.
5. Activate the workflow; message the bot to test.
Make equivalent: Telegram Bot "Watch Updates" → AI module (OpenAI/Anthropic/Gemini) → Telegram Bot "Send a Text Message".

## L6: Groups and channels
- Group: add an **IF** node so the bot replies only when the text contains `@yourbot` or starts with `/`.
- Channel: make the bot admin; use Send Message with the channel's `@username` or ID as Chat ID; drive it with a Schedule Trigger for daily posts.

## Expected results checklist
- [ ] Bot replies in private chat with the agent's output format.
- [ ] In the group, the bot stays silent unless mentioned.
- [ ] Scheduled message appears in the channel.
- [ ] Token not visible anywhere except the credential store.

## Troubleshooting
| Symptom | Likely cause |
|---|---|
| Bot never responds | Workflow not activated; wrong credential; another webhook already set for the token |
| Bot ignores group messages | Privacy mode on and bot not mentioned |
| "chat not found" | User never pressed Start, or wrong chat ID |
| Can't post to channel | Bot not admin or lacks post permission |
| Replies mix users' conversations | Memory not keyed by chat ID |
