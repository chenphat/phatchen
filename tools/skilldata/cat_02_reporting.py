from _common import S

CATEGORY = "Reporting & presentations"

SKILLS = [
S(11, "monthly-management-report", "Write monthly management reports",
  "Writes the monthly management accounts pack: headline results, P&L, balance sheet, cash flow, KPIs, variance commentary and outlook. Use when someone needs a monthly report, management accounts, month-end pack, MI pack or performance report for leadership, or shares a trial balance and asks what to tell management.",
  ["Trial balance or financial statements for the month, YTD, budget, forecast and prior year", "KPIs and operational data", "Known events in the month",
   "Audience and preferred format (pages, slides, email)"],
  ["Confirm the numbers are closed and reconciled; note anything provisional.",
   "Lead with a one-paragraph headline: result versus budget and prior year, the main reason, and cash position.",
   "Present P&L (month and YTD) with variances, balance sheet movements, cash flow and KPIs in a consistent layout each month.",
   "Write commentary only for material variances: cause, effect, and whether it recurs.",
   "Add outlook: updated full-year landing and key risks/opportunities.",
   "List decisions or actions required from management."],
  """Standard structure:
1. Headlines (5 bullets max)
2. Financial performance: P&L month and YTD vs budget and prior year
3. Balance sheet and working capital
4. Cash flow and liquidity
5. KPIs
6. Outlook and risks
7. Actions/decisions required
Appendix: detailed schedules""",
  ["Numbers in commentary match the tables", "YTD = sum of months", "Balance sheet balances and cash agrees to bank reconciliation", "Same layout as prior month so readers can compare"],
  ["Too much detail and no message", "Explaining variances by restating them", "Not flagging provisional numbers"],
  ["budget-vs-actual-variance", "pl-commentary-automation", "executive-narrative-summary", "kpi-framework-dashboard"]),

S(12, "board-presentation-deck", "Create board presentation decks",
  "Creates board and board-committee finance presentations: performance review, forecast, funding, capital decisions and risk, structured for directors' decisions. Use when someone is preparing a board pack, board deck, directors' meeting slides, CFO update to the board, or needs to turn financials into a board-level story.",
  ["Meeting purpose and decisions required", "Latest financials, forecast and KPIs", "Board's previous questions and actions", "Template/brand and time slot"],
  ["Start from the decisions and approvals the board must give; put them first.",
   "Write the storyline as slide headlines (each a complete sentence stating the insight) before designing slides.",
   "Use one message per slide; support with one chart or table; move detail to appendix.",
   "Include: performance summary, forecast vs budget, cash and funding, key risks, decisions required.",
   "Address actions from prior board meetings explicitly.",
   "Build the deck (use pptx skill if available) and prepare a speaker note per slide plus likely board questions with answers."],
  """- Deck outline with action titles, then the slides
- Executive summary slide and 'decisions required' slide
- Appendix with detailed financials
- Q&A prep sheet""",
  ["Every number agrees to the management accounts", "Headlines are conclusions, not topics", "Decisions requested are explicit with options"],
  ["Death by detail; directors need judgement, not ledgers", "Surprises: bad news should be signalled early and clearly"],
  ["audit-committee-materials", "stakeholder-slide-writing", "monthly-management-report"]),

S(13, "investor-relations-materials", "Draft investor relations materials",
  "Drafts investor relations content: earnings releases, shareholder letters, investor presentations, fact sheets, Q&A scripts and guidance language. Use when someone mentions investors, earnings release, results announcement, investor deck, shareholder update, analyst call script, or lender/investor reporting for a fundraising or listed company.",
  ["Approved financial results and KPIs", "Key messages and guidance", "Disclosure rules (exchange, securities regulator such as SERC in Cambodia, Reg FD equivalent)", "Prior communications for consistency"],
  ["Agree 3-5 key messages and the equity story.",
   "Draft materials with numbers sourced from approved financial statements; define any non-GAAP/non-IFRS measures and reconcile them.",
   "Keep tone balanced: present risks and negative results fairly.",
   "Add forward-looking statement caveats and check guidance language with legal.",
   "Prepare a Q&A document anticipating tough analyst questions.",
   "Check consistency with prior releases and filings."],
  """- Draft release or letter with headline metrics table
- Investor presentation outline
- Non-IFRS reconciliations
- Q&A script""",
  ["All figures tie to approved statements", "Non-IFRS measures defined and reconciled", "No selective disclosure of material information"],
  ["Overly promotional language", "Guidance that has not been approved", "Inconsistent KPI definitions across periods"],
  ["executive-narrative-summary", "board-presentation-deck", "regulatory-filing-prep"]),

S(14, "executive-narrative-summary", "Write executive narrative summaries",
  "Writes concise executive summaries that turn financial results or analysis into a clear story: what happened, why, so what, and what next. Use when someone asks to summarise results, write an exec summary, a CFO commentary, a one-page summary, a BLUF note, or to explain numbers to non-finance leaders.",
  ["The underlying numbers or report", "Audience and what they care about", "Length limit"],
  ["Identify the single most important message and write it as the first sentence.",
   "Support with 3-5 drivers in order of impact, each quantified.",
   "Explain the 'so what': implications for targets, cash, risk.",
   "End with actions or decisions needed.",
   "Remove jargon; define any necessary terms; keep sentences short."],
  """One page: headline sentence, 3-5 quantified bullets, implications, actions. Optionally a small table of key metrics.""",
  ["Every figure ties to source", "Readable by a non-accountant", "Within length limit"],
  ["Burying the message at the end", "Listing numbers without interpretation"],
  ["monthly-management-report", "pl-commentary-automation", "automated-insight-narratives"]),

S(15, "pl-commentary-automation", "Automate P&L commentary writing",
  "Generates consistent P&L and variance commentary from data, and builds a repeatable template or script so commentary can be produced every month. Use when someone wants automated commentary, flux explanations at scale, line-by-line variance notes, or to speed up writing month-end commentary from a trial balance export.",
  ["P&L actuals vs comparatives in a structured file", "Materiality thresholds", "Driver data or notes from budget holders", "House style example"],
  ["Define rules: which lines need commentary (thresholds), sign conventions, wording style.",
   "Compute variances and rank by absolute impact.",
   "For each material line, combine numbers with driver notes into a sentence pattern: 'X was $A (B%) above budget, mainly due to C; expected to [recur/reverse].'",
   "Flag lines where no explanation is available instead of inventing one.",
   "Package as a reusable prompt template or Python script that reads the export and writes commentary.",
   "Have budget holders review; record accepted wording for next month."],
  """- Commentary table by line
- Reusable template/script and instructions
- List of variances awaiting explanation""",
  ["No invented causes; unknown reasons flagged", "Numbers in text match data", "Consistent style"],
  ["Plausible-sounding but fabricated explanations", "Commentary for immaterial lines"],
  ["budget-vs-actual-variance", "automated-insight-narratives", "python-finance-automation"]),

S(16, "consolidated-group-reporting", "Build consolidated group reports",
  "Prepares consolidated group financial reports: combining subsidiaries, FX translation, intercompany eliminations, non-controlling interests and consolidation journals under IFRS 10 / IAS 21. Use when someone has multiple entities, a parent and subsidiaries, needs group accounts, consolidation workpapers, or asks about eliminations, NCI or translation reserves.",
  ["Trial balances for each entity, ownership percentages, acquisition dates", "Intercompany balances and transactions", "Functional currencies and FX rates (closing, average, historical)",
   "Goodwill and fair value adjustments from acquisitions"],
  ["Map each entity's accounts to the group chart of accounts.",
   "Translate foreign subsidiaries: assets/liabilities at closing rate, income/expenses at average (or transaction) rate, equity at historical, difference to translation reserve (OCI).",
   "Eliminate intercompany balances, sales/purchases, dividends and unrealised profit in inventory.",
   "Eliminate investment against subsidiary equity at acquisition; recognise goodwill and NCI.",
   "Allocate profit and OCI to NCI.",
   "Produce consolidated statements with a consolidation worksheet showing each adjustment."],
  """- Consolidation worksheet: entities | adjustments | eliminations | group
- Consolidation journals with explanations
- Group financial statements and NCI schedule""",
  ["Intercompany eliminations net to zero", "Group balance sheet balances", "Translation reserve movement reconciles", "NCI share calculated on correct ownership"],
  ["Mismatched intercompany balances left unreconciled", "Using average rate for balance sheet", "Forgetting unrealised profit elimination"],
  ["intercompany-reconciliation", "fx-exposure-hedging-memo", "segment-cost-center-reporting"]),

S(17, "segment-cost-center-reporting", "Segment and cost center reporting",
  "Builds segment, business-unit and cost-centre reports, including cost allocation (direct, step-down, reciprocal, activity-based) and IFRS 8 operating segment disclosures. Use when someone needs P&L by division, department reports, cost centre budgets, overhead allocation, responsibility accounting, or segment notes.",
  ["Ledger by cost centre/segment", "Allocation bases (headcount, floor space, usage, revenue)", "Management's segment structure and the chief operating decision maker's view"],
  ["Define responsibility structure: cost, revenue, profit and investment centres.",
   "Assign direct costs; choose allocation methods for shared costs and document cause-and-effect bases.",
   "Report controllable vs non-controllable costs separately for performance evaluation.",
   "For IFRS 8, identify operating segments, apply aggregation and quantitative thresholds (10% tests, 75% coverage), and reconcile to entity totals.",
   "Produce reports with budget comparisons per centre."],
  """- Cost centre / segment P&L
- Allocation schedule showing bases and amounts
- IFRS 8 disclosure draft if needed""",
  ["Allocations sum to total shared cost", "Segment totals reconcile to entity results", "Managers judged on controllable items"],
  ["Arbitrary allocations that distort decisions", "Holding managers accountable for allocated costs they cannot control"],
  ["customer-profitability", "product-sku-margin", "consolidated-group-reporting"]),

S(18, "revenue-bridge-waterfall", "Revenue bridge & waterfall analysis",
  "Builds bridges and waterfall charts that explain the movement between two figures (prior year to current, budget to actual, EBITDA walk) by price, volume, mix, FX, new/lost customers and other drivers. Use when someone asks for a bridge, walk, waterfall chart, or to explain what drove the change in revenue, margin or profit.",
  ["Start and end values with underlying detail (by product/customer/region)", "Volume and price data", "FX rates if multi-currency"],
  ["Decide the bridge order (e.g. volume, then price, then mix, then FX) and keep it consistent.",
   "Compute each effect: volume = (Q1 − Q0) × P0; price = (P1 − P0) × Q1; mix from product shares; FX = current at actual rate − current at prior rate.",
   "Check the effects sum exactly to the total change; show any residual explicitly.",
   "Build the waterfall chart with increases and decreases clearly coloured.",
   "Write one-line explanations for each bar."],
  """- Bridge table with each effect and total check
- Waterfall chart
- Commentary per driver""",
  ["Bars sum to the end value", "Method and order stated", "Sign conventions correct"],
  ["A large unexplained 'other' bar", "Changing the order of effects between periods"],
  ["budget-vs-actual-variance", "dataviz-framework", "pricing-margin-model"]),

S(19, "stakeholder-slide-writing", "Stakeholder presentation slide writing",
  "Writes clear finance slides for non-board audiences (management, staff, banks, partners): action titles, concise bullets, the right chart and speaker notes. Use when someone needs slide text, a deck, a presentation for a finance topic, or wants an existing deck rewritten to be clearer.",
  ["Audience, purpose and time slot", "Content and data", "Template"],
  ["Write the storyline as a sequence of action titles first.",
   "For each slide choose one visual (chart, table, diagram) that proves the title.",
   "Keep body text to the minimum; move detail to notes or appendix.",
   "Tailor terminology to audience; explain finance terms for non-finance staff.",
   "Add speaker notes and anticipated questions."],
  """Slide-by-slide outline: title, visual, 2-4 bullets, speaker note. Build the file with the pptx skill if requested.""",
  ["Titles read as a story alone", "Every number sourced", "Accessible: readable font sizes, colour not the only signal"],
  ["Topic titles ('Revenue') instead of messages", "Overcrowded slides"],
  ["board-presentation-deck", "finance-training-guides", "dataviz-framework"]),

S(20, "finance-team-performance-review", "Create finance team performance reviews",
  "Creates performance reviews of the finance function itself: close timeliness, accuracy, forecast accuracy, cost of finance, service levels and improvement plans. Use when someone wants to assess how the finance team is performing, build a finance function scorecard, benchmark the finance department, or prepare a finance operations review.",
  ["Close calendar and actual completion days", "Error/adjustment counts, audit findings", "Forecast accuracy history", "Finance cost and FTEs", "Stakeholder feedback"],
  ["Define dimensions: efficiency (cost of finance as % revenue, FTE per revenue), effectiveness (forecast accuracy, decision support), quality (post-close adjustments, audit findings), timeliness (close days, reporting deadlines).",
   "Collect data and benchmark against targets or peers.",
   "Survey or interview stakeholders for service perception.",
   "Identify strengths, gaps and root causes.",
   "Agree an improvement plan with owners and targets."],
  """- Finance function scorecard
- Findings and root causes
- Improvement plan""",
  ["Metrics defined consistently over time", "Feedback from users included"],
  ["Measuring only speed and ignoring quality", "Turning a function review into individual blame"],
  ["fast-close-acceleration", "finance-transformation-roadmap", "performance-review-framework"]),
]
