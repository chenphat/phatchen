from _common import S

CATEGORY = "FP&A · Financial planning"

SKILLS = [
S(1, "annual-budget-model", "Build annual budget models from scratch",
  "Builds a complete annual operating budget from a blank sheet: revenue, COGS, opex by department, headcount, capex and a budgeted P&L, balance sheet and cash flow. Use whenever someone asks to create, set up or restructure a budget, an annual operating plan (AOP), a departmental budget or a budget template, or says they are starting budget season, even if they only mention 'next year's numbers' or a spreadsheet for planning.",
  ["Entity, currency, fiscal year and the reporting framework", "Prior-year actuals (P&L by month, ideally by cost centre) and the current year forecast",
   "Strategic targets from management: growth, margin, headcount, cash floor", "Known drivers: price, volume, salary increments, inflation, FX, new products or sites",
   "Approval structure: who owns each line and who signs off"],
  ["Agree the budget architecture: tabs for Assumptions, Revenue, COGS, Payroll, Opex by cost centre, Capex, Financial statements and Checks. Keep inputs on one sheet and colour-code inputs vs formulas.",
   "Set the base: normalise prior-year actuals for one-offs (restructuring, windfalls, reclassifications) so the budget starts from a clean run-rate.",
   "Build revenue bottom-up from drivers (units × price, customers × ARPU, capacity × utilisation) and reconcile it top-down to management's growth target. Show the gap explicitly.",
   "Build COGS from standard costs or margin assumptions per product line; separate variable from fixed costs so the model flexes with volume.",
   "Build payroll from a headcount roster (role, start month, salary, on-costs, increments) rather than a single lump; add vacancy factor.",
   "Budget opex by cost centre using the right method per line: zero-based for discretionary spend, incremental for stable costs, contract-based for leases and licences.",
   "Add capex and depreciation, then derive the budgeted balance sheet (working capital days, debt, equity) and an indirect cash flow so the three statements balance.",
   "Phase every line by month using seasonality from history, not a flat /12, and list the key assumptions and risks on a summary page for approvers."],
  """Deliver a workbook (use the xlsx skill if available) or a structured table set containing:
- **Assumptions** sheet with every driver, its source and owner
- **Monthly budget P&L**, balance sheet and cash flow, with full-year totals
- **Summary dashboard**: revenue, gross margin %, EBITDA, headcount, closing cash vs prior year and target
- **Bridge** from prior-year actual to budget (volume, price, cost inflation, new initiatives)
- **Checks** tab showing balance sheet balances, cash ties, monthly sums equal annual""",
  ["Balance sheet balances in every month and cash flow closing cash equals balance sheet cash", "Monthly phasing sums exactly to annual figures",
   "No hard-coded numbers inside formulas; every input traceable to the assumptions sheet", "Budget vs prior year movements are explainable by a named driver",
   "Headcount cost per FTE is plausible compared with prior year"],
  ["Spreading annual numbers evenly across months, which wrecks variance analysis later", "Building only a P&L so the cash consequences of the plan are invisible",
   "Mixing budget versions without version control; label each version and date it", "Letting sandbagged or 'hockey-stick' targets in without challenging the drivers"],
  ["rolling-forecast", "driver-based-revenue-model", "headcount-capacity-planning", "budget-vs-actual-variance", "zero-based-budgeting"]),

S(2, "rolling-forecast", "Create rolling 12-month forecasts",
  "Creates and updates a rolling 12-month (or 18-month) forecast that re-forecasts forward periods each month from latest actuals and drivers. Use when someone mentions a rolling forecast, re-forecast, latest estimate (LE), outlook, 'forecast for the next 12 months', 3+9 / 6+6 forecasts, or wants to replace a static annual budget with continuous planning.",
  ["Latest closed month actuals and the prior forecast", "Driver assumptions and any changes (pipeline, pricing, hiring plan, cost inflation)",
   "Forecast horizon and cadence (monthly 12-month rolling is the default)", "The budget, so forecast can be compared with it"],
  ["Lock the actuals: replace the oldest forecast month with closed actuals and add a new month at the end of the horizon.",
   "Review drivers with owners: what changed since last month (orders, churn, hiring, prices, FX)? Record each change with its reason.",
   "Re-forecast at driver level, not by tweaking outputs; keep a log of manual overrides.",
   "Compare the new forecast with the previous forecast and with budget; build a forecast-to-forecast bridge by driver.",
   "Track forecast accuracy: for each closed month, record forecast error versus what was forecast 1, 3 and 6 months earlier.",
   "Summarise the outlook: full-year landing (actual YTD + forecast), risks and opportunities with values and probability."],
  """- Updated 12-month forecast table (month columns, actual months labelled 'A', forecast 'F')
- Full-year outlook: YTD actual + remaining forecast, versus budget and prior forecast
- Bridge: prior forecast → current forecast by driver
- Risks & opportunities register (description, value, probability, owner)
- Forecast accuracy table (MAPE or % error by line)""",
  ["Actual months agree with the general ledger", "Horizon is still 12 months after the roll", "Every material change versus last forecast has a stated driver",
   "Full-year outlook arithmetic is correct (YTD actual + forecast remaining)"],
  ["Anchoring on the budget and refusing to move the forecast when facts change", "Overwriting the previous forecast instead of keeping versions for accuracy tracking",
   "Forecasting at too much detail so the monthly update becomes a mini-budget"],
  ["annual-budget-model", "scenario-sensitivity-analysis", "cash-flow-forecast-13-week", "budget-vs-actual-variance"]),

S(3, "scenario-sensitivity-analysis", "Run multi-scenario sensitivity analysis",
  "Runs base, upside and downside scenarios and sensitivity tables (one-way, two-way, tornado) on a model's key drivers to show how profit, cash or valuation respond. Use when someone asks 'what if', wants best/worst case, stress tests, sensitivity or data tables, tornado charts, or needs to know which assumptions matter most, including CVP 'what-if' questions in cost accounting.",
  ["The model or the calculation to flex (P&L, cash, NPV, unit cost)", "List of candidate drivers and their plausible ranges",
   "Output metrics of interest (EBITDA, net income, cash low point, NPV, covenant headroom)", "Any correlations between drivers (e.g. volume falls when price rises)"],
  ["Identify the 5-8 drivers that plausibly matter; agree ranges based on history or evidence, not arbitrary ±10%.",
   "Run one-way sensitivities: flex each driver low/high holding others at base, record the change in the output metric.",
   "Rank results in a tornado chart to show which drivers dominate.",
   "Build two-way tables for the top two interacting drivers (e.g. price × volume, WACC × terminal growth).",
   "Define coherent scenarios (base, upside, downside, severe) as combinations of driver values with a narrative for each, keeping correlated drivers consistent.",
   "Where uncertainty is wide, optionally run a simple Monte Carlo (in Python) and report percentiles rather than a single number.",
   "Report break-points: the value of a driver at which the decision or covenant flips."],
  """- Scenario table: drivers (rows) × scenarios (columns), with the narrative for each
- Output comparison: metrics by scenario and difference from base
- Tornado chart and two-way sensitivity grid
- Break-even / tipping-point values and recommended actions or triggers""",
  ["Base case reproduces the original model output exactly", "Scenario inputs are internally consistent", "Sign and size of each sensitivity is intuitive; investigate surprises",
   "Ranges are justified with evidence"],
  ["Flexing everything by the same percentage, which hides the fact that some drivers are far more volatile", "Presenting a 'downside' that is still optimistic",
   "Ignoring correlations, creating impossible combinations"],
  ["rolling-forecast", "breakeven-contribution-margin", "dcf-valuation", "roi-npv-investment-case"]),

S(4, "driver-based-revenue-model", "Build driver-based revenue models",
  "Designs revenue models built from operational drivers (volume, price, customers, conversion, churn, capacity, utilisation) instead of trend lines. Use when someone wants to forecast or budget revenue, model sales by product or channel, link revenue to KPIs, build a SaaS/subscription or pipeline-based revenue forecast, or explain what really drives the top line.",
  ["Business model: products, channels, pricing structure, contract types", "Historical revenue and driver data (units, customers, price, orders, pipeline)",
   "Known plans: launches, price changes, new sites, sales hires", "Revenue recognition pattern (point in time vs over time)"],
  ["Map the revenue equation for each stream, e.g. Revenue = Customers × Orders per customer × Average order value; or Beginning ARR + New + Expansion − Churn.",
   "Pull history for each driver and test that the equation reproduces actual revenue within tolerance.",
   "Set forward assumptions per driver with evidence (capacity, pipeline coverage, market growth, price lists).",
   "Model timing: ramp-up of new sales reps, seasonality, contract start dates, recognition over time for subscriptions or projects.",
   "Separate bookings, billings and recognised revenue where they differ, and link billings to receivables.",
   "Add sanity metrics: implied market share, revenue per rep, price per unit vs history."],
  """- Driver tree diagram (text or chart) showing how drivers multiply into revenue
- Monthly revenue model by stream with driver rows visible above each revenue line
- Back-test table: model vs actual for historic periods
- Assumption log with sources""",
  ["Back-test error on history is small and explained", "Revenue recognition timing matches the contract terms", "Implied KPIs are plausible versus history and peers"],
  ["Forecasting revenue with growth percentages that no driver supports", "Confusing bookings with recognised revenue", "Ignoring capacity constraints"],
  ["annual-budget-model", "unit-economics-analysis", "market-sizing-tam", "revenue-recognition-memo"]),

S(5, "headcount-capacity-planning", "Headcount and capacity planning",
  "Plans headcount and workforce capacity: roster-based people cost, hiring plans, attrition, productivity ratios and the cost of each new role. Use when someone asks about headcount budgets, workforce or staffing plans, people cost, FTE planning, hiring timing, capacity versus demand, or 'how many people do we need'.",
  ["Current roster: role, department, grade, salary, start date, FTE (anonymise names if possible)", "Demand drivers: volume, customers, projects, transactions per FTE",
   "Salary increments, bonus, social security / NSSF and benefit on-cost rates", "Attrition rate, time-to-hire and planned hires"],
  ["Build a roster-level model with one row per position (filled or open) so cost can be traced.",
   "Calculate fully loaded cost: base, allowances, bonus, employer contributions, benefits, equipment, recruiting cost.",
   "Link required capacity to demand drivers (e.g. 1 accountant per 2,000 invoices a month) and calculate the gap.",
   "Phase hires with realistic start dates and ramp-up productivity; apply attrition and backfill lag.",
   "Summarise by department and month: FTE, cost, cost per FTE, revenue per FTE.",
   "Show alternatives for gaps: hire, overtime, outsource, automate, with cost comparison."],
  """- Roster model and monthly FTE/cost summary by department
- Capacity vs demand chart and gap analysis
- Hiring plan with start months and approvals required
- Key ratios: revenue per FTE, people cost % of revenue""",
  ["FTE count reconciles to HR records", "Payroll cost reconciles to payroll ledger for actual months", "On-cost rates are correct for the jurisdiction (verify current rates)"],
  ["Budgeting new hires from 1 January when they will realistically start mid-year", "Ignoring on-costs, which can add a significant percentage to base pay",
   "Including identifiable personal salary data in widely shared files"],
  ["annual-budget-model", "make-vs-buy-decision", "job-descriptions-finance"]),

S(6, "capex-planning-justification", "Capital expenditure planning & justification",
  "Builds capital expenditure plans and capex request justifications: project list, cost estimates, phasing, depreciation impact, NPV/IRR/payback and approval memo. Use when someone needs a capex budget, capital request form, investment approval paper, equipment or facility purchase justification, or wants to prioritise competing capital projects.",
  ["Project description, purpose and alternatives considered", "Cost estimate (quotes, installation, training, contingency) and timing",
   "Expected benefits: revenue, savings, avoided costs, risk reduction", "Useful life, residual value, depreciation method, tax allowances", "Hurdle rate / WACC and approval thresholds"],
  ["Classify each project: maintenance, compliance, growth, efficiency; treat mandatory projects separately from discretionary ones.",
   "Build the cash flow profile: capex outflows, incremental operating cash flows, working capital, tax effects, residual value.",
   "Calculate NPV, IRR, payback and discounted payback; add sensitivity to the two biggest assumptions.",
   "Show P&L impact: depreciation, opex changes, and impact on EBITDA vs EBIT.",
   "Check capitalisation criteria (IAS 16) so items that are really repairs are expensed.",
   "For a portfolio, rank projects by NPV per unit of capital (profitability index) within the budget limit.",
   "Write the approval memo: need, options, recommendation, financials, risks, post-investment review plan."],
  """- Capex schedule by project and month
- Investment appraisal table (NPV, IRR, payback, PI) with sensitivity
- 1-2 page approval memo with recommendation
- Depreciation and P&L impact schedule""",
  ["Cash flows are incremental (with-project minus without-project)", "Sunk costs excluded; opportunity costs included", "Discount rate matches the risk and currency of cash flows",
   "Capitalisation follows IAS 16 / policy"],
  ["Including financing costs in project cash flows and then also discounting at WACC (double counting)", "Optimistic benefit timing", "No post-implementation review"],
  ["roi-npv-investment-case", "fixed-asset-depreciation-schedule", "business-case-writeup"]),

S(7, "cash-flow-forecast-13-week", "Cash flow forecasting (13-week & annual)",
  "Builds direct-method 13-week cash flow forecasts and indirect annual cash forecasts, including receipts, payments, payroll, tax, debt service and minimum cash buffers. Use whenever someone asks about cash forecasting, liquidity runway, a 13-week cash flow, TWCF, 'will we run out of cash', weekly cash planning, or lender cash reporting.",
  ["Opening bank balances by account and currency", "AR ageing and customer payment patterns; AP ageing and payment terms", "Payroll dates, tax payment dates, rent, loan repayments, capex",
   "Committed facilities and minimum cash requirement"],
  ["Choose method: direct (receipts/payments by week) for 13 weeks; indirect (from forecast P&L and balance sheet) for 12-month or annual.",
   "Forecast receipts customer by customer for large accounts, and by collection curves (e.g. % collected in week 1, 2, 3 after due date) for the rest.",
   "Forecast payments: payroll calendar, supplier runs per terms, taxes per calendar, debt service per schedule, and one-offs.",
   "Calculate weekly net flow, closing cash and headroom versus minimum cash and undrawn facilities.",
   "Each week, roll forward and compare actual vs forecast by line (variance ≥ threshold explained).",
   "Identify levers if headroom is thin: collections push, payment timing, facility draw, capex deferral."],
  """- 13-week table: opening cash, receipts by category, payments by category, net flow, closing cash, facility headroom
- Chart of closing cash vs minimum cash line
- Variance report: last week's forecast vs actual
- Action list for the lowest-cash weeks""",
  ["Opening cash agrees to bank statements", "Closing cash of week n equals opening of week n+1", "Receipts are not more optimistic than historical collection patterns",
   "Non-cash items (depreciation, accruals) excluded from the direct forecast"],
  ["Forecasting receipts from invoices due rather than when customers really pay", "Forgetting quarterly or annual items (tax, insurance, bonuses)",
   "Mixing currencies without conversion"],
  ["daily-cash-position", "short-term-liquidity-forecast", "working-capital-optimization", "debt-covenant-tracking"]),

S(8, "budget-vs-actual-variance", "Variance analysis — budget vs actuals",
  "Performs budget-vs-actual and forecast-vs-actual variance analysis, including flexible budgets and standard-cost variances (price, quantity/usage, efficiency, volume, mix, spending), and writes the commentary. Use whenever someone shares actuals and budget, asks why results differ from plan, needs BvA, flux or variance commentary, or studies material, labour and overhead variances in cost accounting.",
  ["Actuals and budget (and forecast/prior year) at the same granularity", "Volumes and standard costs/prices if decomposing variances", "Materiality thresholds (e.g. ±10% and ±$X)",
   "Business context: events, price changes, timing issues"],
  ["Align data: same chart of accounts, period and sign convention (favourable/adverse clearly defined).",
   "Calculate absolute and % variances; filter by materiality thresholds so commentary focuses on what matters.",
   "Flex the budget to actual volume to separate the volume effect from price/efficiency effects.",
   "Decompose: sales price, volume and mix variances; material price and usage; labour rate and efficiency; variable overhead spending and efficiency; fixed overhead spending and volume.",
   "Classify each variance as timing, permanent, one-off, or error/misclassification.",
   "Write commentary for each material variance: what happened, why, impact, whether it will recur, and the action."],
  """- Variance table: Actual | Budget | Variance | % | F/A | Comment
- Variance decomposition schedule (with formulas shown) where volumes are available
- Executive summary of the top 3-5 drivers
- Forecast implications (what changes for the full year)""",
  ["Variances sum to total difference (decomposition reconciles)", "F/A labels are correct for revenue vs cost lines", "Commentary explains cause, not just restating numbers",
   "Formulas: e.g. Material price variance = (AP − SP) × AQ; usage = (AQ − SQ) × SP"],
  ["Commentary that says 'costs were higher than budget' without a reason", "Comparing actuals to a static budget when volume changed materially",
   "Ignoring offsetting variances that net to zero but hide problems"],
  ["pl-commentary-automation", "monthly-management-report", "revenue-bridge-waterfall", "rolling-forecast"]),

S(9, "kpi-framework-dashboard", "Design KPI frameworks and dashboards",
  "Designs finance KPI frameworks and dashboards: choosing metrics tied to strategy, defining formulas and owners, setting targets and thresholds, and laying out the dashboard. Use when someone asks for KPIs, metrics, a scorecard, balanced scorecard, finance dashboard, CFO dashboard, or wants to know what to measure.",
  ["Strategy and objectives of the business or unit", "Audience (board, management, operations) and decisions they make", "Available data sources and refresh frequency",
   "Existing KPIs and pain points"],
  ["Start from objectives: for each objective list the decision it informs and 1-3 KPIs that move with it (mix leading and lagging indicators).",
   "Write a KPI dictionary: name, formula, data source, frequency, owner, target, thresholds (red/amber/green), and caveats.",
   "Limit to 8-12 headline KPIs per audience; push the rest to drill-downs.",
   "Design the layout: headline tiles with trend and target, then trends, then drill-down tables; consistent periods and units.",
   "Specify data refresh, validation rules and who certifies the numbers.",
   "Pilot with users and remove metrics nobody uses."],
  """- KPI dictionary table
- Dashboard wireframe or built dashboard (use dataviz skill or an artifact page)
- Data lineage notes and refresh schedule""",
  ["Each KPI has one clear formula and owner", "KPIs cover financial and operational drivers", "Targets are consistent with the budget"],
  ["Dashboards with 40 metrics and no story", "Vanity metrics that do not drive decisions", "Different teams calculating the same KPI differently"],
  ["dataviz-framework", "monthly-management-report", "unit-economics-analysis"]),

S(10, "working-capital-optimization", "Working capital optimization models",
  "Models and improves working capital: DSO, DIO, DPO, cash conversion cycle, the cash released by improving each, and the action plan. Use when someone asks about working capital, cash conversion cycle, receivable or inventory days, payment terms, freeing up cash, or net working capital targets.",
  ["Revenue, COGS and purchases for the period", "AR, inventory and AP balances (monthly if possible) and ageing", "Payment terms by customer and supplier",
   "Benchmarks or targets"],
  ["Calculate DSO = AR / revenue × days, DIO = inventory / COGS × days, DPO = AP / COGS (or purchases) × days, and CCC = DSO + DIO − DPO, using averages and consistent days.",
   "Trend each metric monthly and compare to terms and benchmarks.",
   "Quantify the cash impact of each day of improvement: e.g. one day of DSO = annual revenue / 365.",
   "Diagnose drivers: overdue customers, disputes, billing delays; slow-moving stock, safety stock policy; early payments to suppliers.",
   "Build an action plan with owner, target days, cash release and timeline; note trade-offs (supplier relationships, stock-outs, discounts).",
   "Build the model so targets flow into the cash forecast."],
  """- Working capital metrics table and trend chart
- Cash release by lever (bar chart or table)
- Action plan table with owners and dates""",
  ["Days calculations use consistent bases and averages", "Seasonality considered", "Cash release figures reconcile to balance changes"],
  ["Stretching suppliers in a way that harms supply or breaches terms", "Using period-end balances distorted by one-off events"],
  ["cash-flow-forecast-13-week", "short-term-liquidity-forecast", "product-sku-margin"]),
]
