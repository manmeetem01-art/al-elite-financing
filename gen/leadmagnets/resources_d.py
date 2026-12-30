"""Batch E lead magnet: furnace emergency checklist (the platform comparison reuses the provider scorecard)."""
RESOURCES = []

def body_furnace(d):
    d.section("First hour: safety, then warmth", "Step 1 of 5")
    d.check(["Thermostat batteries and settings checked", "Breaker, fuse and furnace power switch checked", "Air filter checked (a clogged filter trips the limit switch)", "Gas valve open (gas units); if you smell gas, leave and call the utility from outside", "Carbon monoxide alarm has power", "Space heaters only in occupied rooms, never on extension cords", "Faucets dripping if pipes run through unheated spaces and it's below freezing", "Asked the HVAC company about a temporary heater for a day or two"])
    d.fields([("Date and time furnace failed", None), ("Furnace age (years) and model", None), ("Outdoor temperature / forecast", None), ("HVAC company and technician", None)])

    d.section("Repair or replace?", "Step 2 of 5")
    d.fields([("Diagnosis (in writing)", None), ("Failed part (ask to see it)", None), ("Repair quote ($)", None), ("Replacement quote ($)", None)])
    d.tick_grid(["Cracked heat exchanger (replace)", "Furnace over 15 years", "Repair near half of replacement cost", "Failed repeatedly in last two winters", "Under 12 years, single failed part (repair)", "Second opinion requested"])
    d.callout("Rule of thumb", "Repair a younger furnace with one failed part. Replace for a cracked heat exchanger at any age, or an old furnace needing a major repair.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Furnace model and AFUE", "Sized from load calculation? (Y/N)", "Venting / gas line / electrical changes", "Thermostat and haul-away included?", "Permits included?", "Parts / labor warranty (years)", "Weekday vs after-hours price", "Cash price", "Financed price (if different)", "TOTAL"])
    d.callout("Ask", "What is the price if I pay cash or use my own lender? If I wait until a weekday, does the price change?")

    d.section("Financing comparison and bad-credit steps", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Utility rebate / assistance", None, False), ("C", "Down payment from savings", None, False), ("D", "Amount to finance  =  A − B − C", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Company standard plan", "Company promo plan", "Independent lender 1", "Independent lender 2"])
    d.h2("If your credit is on the lower side")
    d.check(["Reduced the amount (standard-efficiency, rebates, down payment)", "Checked options with a soft-pull pre-qualification first", "Co-applicant with stronger credit (if available)", "Income documents ready (pay stubs / bank statements)", "Asked about a second-look lender if declined", "Avoided 'no credit check' / 'guaranteed approval' offers (rent-to-own or very high cost)"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the company paid, and when does my first payment start?", "Who registers the warranty?"])
    d.tick_grid(["Repair now", "Replace: standard efficiency", "Replace: high efficiency", "Replace with heat pump / dual fuel"])
    d.multi("Decision, dates and notes", 70)
    d.cta("Ready to compare HVAC financing?", "alelitefinancing.com/hvac-financing/bad-credit-hvac-financing/ reaches lenders who fund furnaces and HVAC work in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="furnace-emergency-checklist", blog="/blog/emergency-furnace-replacement/", pages=6,
    spec=dict(title="Furnace Emergency Checklist & Financing Planner", tag="Furnace emergency checklist", kicker="Free checklist · when the furnace fails in winter",
              title_lines=["Furnace Emergency", "Checklist & Planner"],
              subtitle="Stay safe and warm tonight, decide repair or replace, compare quotes on the same lines and finance the furnace without overpaying, including steps for lower credit.",
              inside=["First-hour safety checklist", "Repair-or-replace test", "Quote comparison table", "Amount-to-finance calculator", "Bad-credit approval steps", "Lender questions and decision"], body=body_furnace),
    headline="Keep the house warm tonight and <em>finance the furnace</em> without overpaying",
    pitch="A free fillable checklist for a furnace failure: safety steps, repair-or-replace test, quote comparison, bad-credit approval steps and a financing comparison table.",
    bullets=["First-hour safety and warmth checklist", "Repair-or-replace test", "Quote comparison on 11 lines", "Bad-credit approval steps and offers to avoid"],
))


def body_heatpump(d):
    d.section("Installed in 2025? Claim the credit now", "Step 1 of 5")
    d.p("The federal 25C credit ended for property placed in service after December 31, 2025. If your heat pump, furnace or AC went in during 2025, claim it on your 2025 return.")
    d.check(["System placed in service on or before December 31, 2025 (installer's invoice shows the date)", "Equipment model numbers and manufacturer certification kept", "Form 5695, Part II completed with the 2025 return", "Amount: 30% of eligible cost, up to $2,000 (heat pump) or $600 (furnace / AC), within the $3,200 annual cap"])
    d.fields([("Install date", None), ("Equipment and model numbers", None), ("Eligible cost ($)", None), ("Credit claimed ($)", None)])

    d.section("2026 rebate finder", "Step 2 of 5")
    d.p("For a 2026 installation there is no federal credit. Work through each source and write down what you qualify for; every dollar reduces the amount you finance.")
    d.table(["Program", "Amount", "Who files", "Status / notes"], ["Electric utility rebate", "Gas utility rebate", "State or city program", "HEAR rebate (income-eligible, where launched)", "HOMES rebate (where launched)", "Manufacturer promotion", "Utility on-bill financing", "TOTAL REBATES"])
    d.callout("Where to look", "Your utility's website (search 'rebates'), your state energy office for HEAR/HOMES status, and the contractor, who usually files instant rebates on the invoice.")

    d.section("Heat pump vs furnace: quote comparison", "Step 3 of 5")
    d.table(["Line", "Heat pump quote", "Furnace (+AC) quote", "Dual-fuel quote"], ["Company and licence #", "Equipment model numbers", "Capacity at design temperature", "Efficiency (HSPF2 / SEER2 / AFUE)", "Load calculation done? (Y/N)", "Electrical / ductwork changes", "Rebates applied on invoice", "Estimated annual energy cost", "Parts / labor warranty", "Cash price", "Financed price (if different)", "TOTAL"])

    d.section("Amount to finance and monthly payment", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Total rebates (Step 2)", None, False), ("C", "Down payment from savings", None, False), ("D", "Amount to finance  =  A − B − C", None, True), ("E", "Estimated monthly energy saving vs old system", "From the contractor's estimate", False)])
    d.table(["Term", "Monthly payment", "Total interest", "Net of energy saving (payment − E)"], ["36 months", "60 months", "84 months", "120 months"])
    d.callout("Rule of thumb", "Use the HVAC financing calculator at alelitefinancing.com/tools/hvac-financing-calculator/ with amount D and a lender's quoted APR. Match the term to a fraction of the system's 15–20 year life.")

    d.section("Financing comparison and decision", "Step 5 of 5")
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Contractor standard plan", "Contractor promo plan", "Utility on-bill financing", "Independent lender 1", "Independent lender 2"])
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Heat pump", "Furnace + AC", "Dual fuel", "Repair and wait"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare HVAC financing?", "alelitefinancing.com/hvac-financing/ reaches lenders who fund heat pumps, furnaces and AC in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="heat-pump-incentive-financing-checklist", blog="/blog/heat-pump-tax-credit-2026/", pages=6,
    spec=dict(title="2026 Heat Pump & HVAC Incentive and Financing Checklist", tag="Heat pump incentive checklist", kicker="Free checklist · after the federal credit ended",
              title_lines=["2026 Heat Pump & HVAC", "Incentive & Financing Checklist"],
              subtitle="Claim a 2025 install correctly, find every utility, state and HEAR/HOMES rebate you still qualify for in 2026, compare heat pump and furnace quotes, and finance only what's left.",
              inside=["2025 install credit claim steps", "2026 rebate finder", "Heat pump vs furnace quote comparison", "Amount-to-finance calculator", "Financing comparison table", "Lender questions and decision"], body=body_heatpump),
    headline="Find every 2026 rebate you still qualify for, then <em>finance only what's left</em>",
    pitch="A free fillable checklist: 2025-install credit claim steps, a rebate finder for utility, state and HEAR/HOMES programs, quote comparison, amount-to-finance calculator and lender questions.",
    bullets=["Still-eligible 2025 install: Form 5695 steps", "Rebate finder: utility, state, HEAR and HOMES", "Heat pump vs furnace quote comparison", "Amount-to-finance and monthly payment worksheet"],
))


def body_pipes(d):
    d.section("First hour: thaw or shut off", "Step 1 of 5")
    d.h2("If frozen (no water, no leak)")
    d.check(["Faucet opened (hot and cold)", "Frozen section located (exterior wall, crawlspace, garage, under sink)", "Warmed gently from the faucet end: hair dryer, heating pad, warm towels; no flame", "Cabinet doors opened; other cold faucets dripping", "Heat turned up and kept on", "Plumber called if the section is in a wall or can't be found"])
    d.h2("If burst (water where it shouldn't be)")
    d.check(["Main water valve shut off (location: ____________________)", "Water heater turned off", "Electricity off near water", "Faucets opened to drain lines", "Photos taken before moving anything", "Water removal and drying started; receipts kept", "Plumber called, then insurer notified"])

    d.section("Damage and claim log", "Step 2 of 5")
    d.fields([("Date and time discovered", None), ("Outdoor temperature / thermostat setting", "Insurers ask whether heat was maintained"), ("Location of the pipe", None), ("Cause stated by plumber", "Ask for it on the invoice"), ("Insurer and policy number", None), ("Claim number and date filed", None), ("Deductible ($)", None), ("Adjuster name and phone", None)])
    d.table(["Damaged item / area", "Photos taken? (Y/N)", "Estimated cost", "Covered? (per adjuster)"], ["", "", "", "", "", ""])
    d.callout("Keep", "Plumber's invoice with cause, remediation invoices, receipts for fans/dehumidifiers, photos of the pipe before repair and of every damaged area.")

    d.section("Plumber quote comparison", "Step 3 of 5")
    d.table(["Line", "Plumber 1", "Plumber 2", "Plumber 3"], ["Company and licence #", "Call-out / emergency fee", "Thaw or repair price", "Opening and closing walls", "Other sections to insulate / reroute", "Pipe material (copper, PEX, galvanized, PB)", "Repipe recommended? Price", "Permit and warranty", "Weekday vs after-hours price", "Cash price", "Financed price (if different)", "TOTAL"])

    d.section("What insurance pays, what you finance", "Step 4 of 5")
    d.calc([("A", "Plumber + remediation + repairs total", None, False), ("B", "Insurer's approved payment", "After the deductible", False), ("C", "Savings you'll put in", None, False), ("D", "Amount to finance  =  A − B − C", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Plumber's plan", "Independent lender 1", "Independent lender 2", "0% card (if clearable in time)"])
    d.callout("Rule of thumb", "Small amounts, short terms. A $3,000 repair over 24 months costs far less in interest than over 60.")

    d.section("Prevent the next one, and decide", "Step 5 of 5")
    d.check(["Exposed pipes insulated (foam sleeves / heat tape)", "Exterior hoses disconnected; spigots drained", "Thermostat minimum 55°F, low-temperature alert set", "Gaps near pipes sealed", "Leak sensor or smart shut-off installed", "Shut-off valve labelled and the household knows where it is"])
    d.h2("Questions for every lender")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "Does checking my options use a soft or hard credit inquiry?"])
    d.multi("Decision, dates and notes", 60)
    d.cta("Ready to compare plumbing financing?", "alelitefinancing.com/plumbing-financing/ reaches lenders who fund plumbing repairs and repipes in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="frozen-pipe-emergency-checklist", blog="/blog/what-to-do-if-pipes-freeze/", pages=6,
    spec=dict(title="Frozen Pipe Emergency, Claim & Repair Checklist", tag="Frozen pipe checklist", kicker="Free checklist · frozen and burst pipes",
              title_lines=["Frozen Pipe Emergency,", "Claim & Repair Checklist"],
              subtitle="Thaw safely or shut off fast, log the damage for the insurer, compare plumber quotes on the same lines and finance only what insurance doesn't pay.",
              inside=["First-hour thaw and shut-off steps", "Damage and claim log", "Plumber quote comparison", "Insurance vs financing worksheet", "Prevention checklist", "Lender questions"], body=body_pipes),
    headline="Thaw it, stop the damage, and <em>get the claim and the repair right</em>",
    pitch="A free fillable checklist for frozen and burst pipes: the first-hour steps, shut-off and damage log, insurance claim record, plumber quote comparison and a financing worksheet for what insurance doesn't pay.",
    bullets=["First-hour thaw and shut-off checklist", "Damage photo and claim log", "Plumber quote comparison", "Amount-to-finance and lender questions"],
))


def body_icedam(d):
    d.section("First hour: safe steps", "Step 1 of 5")
    d.check(["Snow raked from the bottom 3 to 4 feet of the roof from the ground (roof rake, no ladder)", "Fan pointed at the underside of the roof in the attic; bath fans and lights venting into the attic closed off", "Calcium chloride tube (not rock salt) laid across the dam to melt a channel", "Buckets under drips; belongings moved; ceiling bulge drained into a bucket", "Photos taken of the ice, the roof edge, the ceilings and every damaged item", "Steam removal booked with a professional"])
    d.callout("Never do this", "Do not chip or pry ice with a hammer, pick or shovel. Do not use a torch, heat gun or boiling water. Do not climb an icy roof or ladder. Do not pour rock salt on shingles.")
    d.fields([("Date and time first noticed", None), ("Outdoor temperature / snowfall", None), ("Where water is entering inside", None), ("Roof age (years) and type", None)])

    d.section("Damage and claim log", "Step 2 of 5")
    d.fields([("Insurer and policy number", None), ("Deductible ($)", None), ("Claim number and date filed", None), ("Adjuster name and phone", None)])
    d.table(["Damaged item / area", "Photos taken? (Y/N)", "Estimated cost", "Covered? (per adjuster)"], ["Ceiling / drywall", "Insulation", "Flooring", "Belongings", "Gutters / fascia", "Roof / decking / flashing"])
    d.callout("Keep", "Receipts for steam removal, fans and drying; the contractor's written cause of damage; photos before cleanup. Ask the adjuster in writing what is covered and whether emergency measures are reimbursed.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Ice removal price (per hour / minimum)", "Roof repair: shingles / flashing / valley", "Decking replacement (per sheet)", "Ice-and-water shield at eaves", "Attic air sealing", "Insulation R-value and price", "Soffit / ridge ventilation, baffles", "Rebates applied", "Warranty", "Cash price", "TOTAL"])

    d.section("Insurance vs financing", "Step 4 of 5")
    d.calc([("A", "Removal + repairs + insulation total", None, False), ("B", "Insurer's approved payment", "After the deductible", False), ("C", "Utility or state rebates", None, False), ("D", "Savings you'll put in", None, False), ("E", "Amount to finance  =  A − B − C − D", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Contractor plan", "Independent lender 1", "Independent lender 2", "Home equity (if re-roofing too)"])
    d.callout("Order of work", "Air seal first, then insulate, then ventilate. Insulating over unsealed gaps does not stop the heat leak that melts the snow.")

    d.section("Prevention and decision", "Step 5 of 5")
    d.check(["Attic floor air sealed (lights, hatch, chimney, plumbing)", "Insulation at the recommended level for the climate zone", "Soffit intake and ridge exhaust clear; baffles keep insulation off soffit vents", "Bath fans and dryer vented outdoors", "Gutters cleared in autumn", "Roof rake stored where it can be reached", "Heat cables considered only as a backup, not the fix"])
    d.h2("Questions for every lender")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "Does checking my options use a soft or hard credit inquiry?"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/roof-financing/roof-repair-financing/ reaches lenders who fund roof repairs, insulation and re-roofing in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="ice-dam-winter-leak-checklist", blog="/blog/ice-dams-removal-cost-insurance-prevention/", pages=6,
    spec=dict(title="Ice Dam & Winter Roof Leak Checklist and Claim Log", tag="Ice dam checklist", kicker="Free checklist · ice dams and winter roof leaks",
              title_lines=["Ice Dam & Winter Roof", "Leak Checklist and Claim Log"],
              subtitle="Remove an ice dam safely, log the damage for your insurer, compare removal, repair and insulation quotes on the same lines, and finance only what isn't covered.",
              inside=["Safe first-hour steps", "Damage and claim log", "Quote comparison table", "Insurance vs financing worksheet", "Prevention checklist", "Lender questions and decision"], body=body_icedam),
    headline="Remove it safely, log the damage for the claim, and <em>fix the cause once</em>",
    pitch="A free fillable checklist for ice dams and winter roof leaks: safe first steps, damage and claim log, removal and insulation quote comparison, what insurance pays versus what to finance, and a prevention list.",
    bullets=["Safe first-hour steps and what never to do", "Damage photo and claim log", "Removal, insulation and roof repair quote comparison", "Insurance vs financing worksheet"],
))


def body_cabinets(d):
    d.section("Measure and count", "Step 1 of 5")
    d.fields([("Doors (count)", None), ("Drawer fronts (count)", None), ("Lower cabinet run (linear ft)", None), ("Upper cabinet run (linear ft)", None)])
    d.table(["Wall / area", "Doors", "Drawer fronts", "Linear ft"], ["Wall 1", "Wall 2", "Wall 3", "Island / peninsula", "Pantry / tall units", "Bathroom vanity"])
    d.callout("Tip", "Measure runs along the front of the cabinets, uppers and lowers separately. Quotes are often per door or per linear foot, so keep both numbers.")

    d.section("Reface or replace? Test the boxes", "Step 2 of 5")
    d.tick_grid(["Boxes square and solid (no sagging or crooked frames)", "No mold, mildew or water damage under the sink", "Drawers open and close smoothly", "Layout works for how I cook", "Cabinets under about 20 years old", "Refacing quote is under half the replacement quote", "Want a new layout or more storage (replace)", "Boxes damaged or swollen (replace)"])
    d.fields([("Cabinet age (years)", None), ("Box material (solid wood / plywood / particleboard)", None), ("Problems noticed", None), ("My leaning: reface / doors only / replace", None)])
    d.callout("Rule of thumb", "If refacing would cost more than about half the price of replacing, replacement is usually the better value. Never reface over water-damaged or swollen boxes.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Reface, doors only, or replace?", "Material and finish (sample seen?)", "Price per door / per linear ft", "Doors and drawer fronts included", "Frame veneer, end panels, moulding", "Hardware (hinges, pulls)", "Time kitchen is out of use", "Warranty (finish / hinges, years)", "Cash price", "Financed price (if different)", "TOTAL"])
    d.callout("Ask", "Is the price the same for cash or with my own lender? What happens if the doors arrive the wrong size?")

    d.section("Amount to finance", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Savings you will put in", None, False), ("C", "Other (rebates, trade-in, gift)", None, False), ("D", "Amount to finance  =  A - B - C", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Contractor plan", "Independent lender 1", "Independent lender 2", "Home equity (larger jobs)"])
    d.h2("If your credit is on the lower side")
    d.check(["Reduced scope (laminate, doors only, bathroom first)", "Checked options with a soft-pull pre-qualification first", "Co-applicant with stronger credit (if available)", "Income documents ready", "Avoided 'no credit check' / 'guaranteed approval' offers"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Door replacement only", "Full refacing", "Replace cabinets", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/remodel-financing/kitchen/ reaches lenders who fund kitchen and bath projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="cabinet-refacing-vs-replacing-worksheet", blog="/blog/cabinet-refacing-cost-vs-replacing/", pages=6,
    spec=dict(title="Cabinet Refacing vs Replacing Cost Worksheet", tag="Cabinet cost worksheet", kicker="Free worksheet · cabinet refacing and replacement",
              title_lines=["Cabinet Refacing vs", "Replacing Cost Worksheet"],
              subtitle="Count your doors and cabinet runs, test whether the boxes are worth keeping, compare reface and replace quotes on the same lines and work out what to finance.",
              inside=["Door and linear-foot counter", "Reface-or-replace test", "Quote comparison table", "Amount-to-finance calculator", "Lower-credit steps", "Lender questions and decision"], body=body_cabinets),
    headline="Count the doors, test the boxes and <em>price refacing against replacing</em>",
    pitch="A free fillable worksheet for cabinet projects: measure and count, test whether the boxes are worth keeping, compare reface and replace quotes on the same lines, and work out what to finance.",
    bullets=["Door, drawer and linear-foot counter", "Reface-or-replace test", "Quote comparison on 11 lines", "Amount-to-finance and lender questions"],
))

def body_fence(d):
    d.section("Measure the runs and gates", "Step 1 of 5")
    d.fields([("Total fence length (linear ft)", None), ("Fence height (ft)", None), ("Walk gates (count)", None), ("Drive gates (count)", None)])
    d.table(["Run", "Length (ft)", "Slope / rock / trees?", "Old fence to remove?"], ["Front", "Left side", "Right side", "Back", "Corner / return", "Other"])
    d.callout("Tip", "Walk the line with a measuring wheel or tape and write each run separately. Quotes are per linear foot, and gates are usually priced on top.")

    d.section("Material and style", "Step 2 of 5")
    d.tick_grid(["Wood privacy", "Chain link", "Vinyl", "Aluminum / ornamental", "Composite", "Pool-code compliant", "Needs HOA approval", "Pets or kids to contain"])
    d.fields([("HOA or city height / style limit", None), ("Property line confirmed by (plat / survey)", None), ("Permit needed? Who pulls it?", None), ("Utilities marked (811) before digging?", None)])
    d.callout("Check first", "Get HOA approval in writing and confirm the boundary before you sign. A fence that has to move after funding costs time and money.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Material, height, post spacing", "Price per linear foot", "Gates included", "Removal and haul-away", "Permit and survey", "Deposit and when balance is due", "Start date and duration", "Warranty (materials and labour)", "Cash price vs financed price", "Total price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? What is the deposit and when is the balance due?")

    d.section("Amount to finance", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Extras not in the quote (removal, permit, survey, stain)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Fence company plan", "Independent lender 1", "Independent lender 2", "Home equity (larger jobs)"])
    d.h2("If your credit is on the lower side")
    d.check(["Reduced scope (front and sides first, back next year)", "Checked options with a soft-pull pre-qualification first", "Co-applicant with stronger credit (if available)", "Income documents ready", "Avoided 'no credit check' / 'guaranteed approval' offers"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/fence-financing/ reaches lenders who fund fence and outdoor projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="fence-quote-financing-worksheet", blog="/blog/fence-companies-that-offer-financing/", pages=6,
    spec=dict(title="Fence Quote and Financing Worksheet", tag="Fence worksheet", kicker="Free worksheet · fence quotes and financing",
              title_lines=["Fence Quote and", "Financing Worksheet"],
              subtitle="Measure your runs and gates, check HOA and boundary rules, compare three fence quotes on the same lines and work out what to finance.",
              inside=["Run and gate measuring sheet", "Material and HOA checklist", "Quote comparison table", "Amount-to-finance calculator", "Lower-credit steps", "Lender questions and decision"], body=body_fence),
    headline="Measure the yard, compare three fence quotes and <em>work out what to finance</em>",
    pitch="A free fillable worksheet for fence projects: measure the runs and gates, compare quotes line by line, check the extras, and calculate the amount to finance and the payment.",
    bullets=["Run and gate measuring sheet", "Quote comparison on 11 lines", "Extras and HOA checklist", "Amount-to-finance and lender questions"],
))

def body_flooring(d):
    d.section("Measure every room", "Step 1 of 5")
    d.fields([("Total area (sq ft)", None), ("Waste allowance (%)", None), ("Total to order (sq ft)", None), ("Stairs (count)", None)])
    d.table(["Room", "Length x width (ft)", "Sq ft", "Old floor to remove?"], ["Living room", "Kitchen", "Hall / entry", "Bedroom 1", "Bedroom 2", "Bathroom", "Other"])
    d.callout("Tip", "Measure each room separately and ask the installer to state the waste allowance. Boxes ordered later may not match the first batch.")

    d.section("Material and subfloor", "Step 2 of 5")
    d.tick_grid(["Hardwood", "Luxury vinyl plank", "Laminate", "Tile", "Carpet", "Needs subfloor check", "Stairs included", "Pets or kids in the home"])
    d.fields([("Old floor type", None), ("Subfloor condition / moisture notes", None), ("Underlayment or pad needed?", None), ("Trim and transitions (count)", None)])
    d.callout("Check first", "Subfloor problems often show up only after the old floor is removed. Ask what the price does if the subfloor needs repair.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Material, brand and grade", "Price per sq ft (material)", "Installer labour per sq ft", "Old floor removal and disposal", "Subfloor prep / levelling", "Underlayment, trim, transitions", "Stairs", "Furniture moving", "Deposit and when balance is due", "Warranty (product and labour)", "Cash price vs financed price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Does the plan cover installation, removal and subfloor, or only the material?")

    d.section("Amount to finance", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Extras not in the quote (subfloor, trim, stairs, removal)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Store plan / card", "Independent lender 1", "Independent lender 2", "Home equity (larger jobs)"])
    d.h2("If you use a 'no interest if paid in full' plan")
    d.check(["Deferred or waived interest? (circle one in the terms)", "Promotional end date written down", "Monthly amount needed to clear the balance in time", "Automatic payment set up above the minimum", "APR after the promotion known"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/flooring-financing/ reaches lenders who fund interior projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="flooring-quote-financing-worksheet", blog="/blog/flooring-companies-that-offer-financing/", pages=6,
    spec=dict(title="Flooring Quote and Financing Worksheet", tag="Flooring worksheet", kicker="Free worksheet · flooring quotes and financing",
              title_lines=["Flooring Quote and", "Financing Worksheet"],
              subtitle="Measure every room with a waste allowance, list the hidden extras, compare three flooring quotes on the same lines and work out what to finance.",
              inside=["Room-by-room measuring sheet", "Material and subfloor checklist", "Quote comparison table", "Amount-to-finance calculator", "Promotional-plan checks", "Lender questions and decision"], body=body_flooring),
    headline="Measure every room, compare three flooring quotes and <em>work out what to finance</em>",
    pitch="A free fillable worksheet for new floors: measure each room with a waste allowance, compare quotes line by line, list the hidden extras, and calculate the amount to finance and the payment.",
    bullets=["Room-by-room square-foot sheet", "Quote comparison on 12 lines", "Hidden extras checklist", "Amount-to-finance and lender questions"],
))

def body_deck(d):
    d.section("Size and design the deck", "Step 1 of 5")
    d.fields([("Deck length x width (ft)", None), ("Total area (sq ft)", None), ("Height above ground (ft)", None), ("Attached to the house? (ledger)", None)])
    d.table(["Feature", "Needed?", "Length / count", "Notes"], ["Railings (linear ft)", "Stairs (steps)", "Gate / privacy screen", "Built-in seating or planters", "Lighting", "Cover or pergola", "Old deck removal"])
    d.callout("Tip", "Sketch the footprint and mark doors, windows and slopes. Builders price by square foot, then add railings, stairs and extras as separate lines.")

    d.section("Materials and rules", "Step 2 of 5")
    d.tick_grid(["Pressure-treated wood", "Cedar", "Composite", "PVC / capped", "Hidden fasteners", "HOA approval needed", "Permit needed", "Property line confirmed"])
    d.fields([("HOA size / height / material limits", None), ("Permit: who pulls it, fee", None), ("Setback from property line (ft)", None), ("Utilities marked (811) before digging?", None)])
    d.callout("Check first", "Get HOA approval in writing and confirm setbacks before you sign. Changes after the loan is funded can delay the job and the final payment.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Material and brand", "Price per sq ft (installed)", "Framing and footings", "Railings and stairs", "Permit and inspections", "Old deck removal", "Lighting / extras", "Deposit and when balance is due", "Start date and duration", "Warranty (materials and labour)", "Cash price vs financed price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? What deposit is due and when is the balance due?")

    d.section("Amount to finance", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Extras not in the quote (railings, lighting, cover, removal)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Offer", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Builder's plan", "Independent lender 1", "Independent lender 2", "Home equity (larger jobs)"])
    d.h2("Match the term to the material")
    d.check(["Wood deck: shorter term, so it is paid off before the next resealing", "Composite deck: longer term only if the interest is still reasonable", "Checked options with a soft-pull pre-qualification first", "Co-applicant with stronger credit (if available)", "Avoided 'no credit check' / 'guaranteed approval' offers"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/deck-financing/ reaches lenders who fund deck and outdoor projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="deck-quote-financing-worksheet", blog="/blog/deck-companies-that-offer-financing/", pages=6,
    spec=dict(title="Deck Quote and Financing Worksheet", tag="Deck worksheet", kicker="Free worksheet · deck quotes and financing",
              title_lines=["Deck Quote and", "Financing Worksheet"],
              subtitle="Size the deck, check permits and HOA rules, compare three builder quotes on the same lines and work out what to finance.",
              inside=["Deck size and design sheet", "Materials, permit and HOA checklist", "Quote comparison table", "Amount-to-finance calculator", "Wood vs composite term guide", "Lender questions and decision"], body=body_deck),
    headline="Size the deck, compare three builder quotes and <em>work out what to finance</em>",
    pitch="A free fillable worksheet for a new deck: size it, choose materials, compare builder quotes line by line, check permits and extras, and calculate the amount to finance and the payment.",
    bullets=["Deck size and design sheet", "Quote comparison on 12 lines", "Permit and extras checklist", "Amount-to-finance and lender questions"],
))

def body_garage(d):
    d.section("Measure the opening", "Step 1 of 5")
    d.fields([("Opening width (ft/in)", None), ("Opening height (ft/in)", None), ("Headroom above the opening (in)", None), ("Single door, double door or two doors?", None)])
    d.table(["Item", "Current", "Wanted", "Notes"], ["Door material", "Insulation", "Windows", "Colour / style", "Opener type", "Wi-Fi / smart features", "Tracks and springs"])
    d.callout("Tip", "Measure the opening and the headroom before you call. Quotes are for a size and a model, and extras like insulation and windows are priced separately.")

    d.section("Repair or replace?", "Step 2 of 5")
    d.tick_grid(["Broken spring", "Door off track", "Sensor fault", "Opener failing", "Dented or rotted panels", "Poor insulation", "Door will not close"])
    d.fields([("Repair quote", None), ("Replacement quote", None), ("Repair as % of replacement", None), ("Age of the current door", None)])
    d.callout("Check first", "Get a repair quote alongside the replacement quote. A repair that costs about half a new door is the case for replacing.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Door model and material", "Insulation value", "Windows / style", "Opener and features", "Tracks, springs, hardware", "Removal of old door", "Labour", "Deposit and when balance is due", "Install date", "Warranty (door, springs, labour)", "Cash price vs financed price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? What is the minimum amount your plan finances?")

    d.section("Finance, card or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Extras not in the quote (opener, insulation, removal)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Company plan / store card", "Independent lender", "Card with promotional rate", "Cash / savings"])
    d.h2("If you use a 'no interest if paid in full' offer")
    d.check(["Deferred or waived interest? (circle one in the terms)", "Promotional end date written down", "Monthly amount needed to clear the balance in time", "Automatic payment set up above the minimum", "APR after the promotion known"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Repair only", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/garage-door-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="garage-door-quote-financing-worksheet", blog="/blog/garage-door-companies-that-offer-financing/", pages=6,
    spec=dict(title="Garage Door Quote and Financing Worksheet", tag="Garage door worksheet", kicker="Free worksheet · garage door quotes and financing",
              title_lines=["Garage Door Quote and", "Financing Worksheet"],
              subtitle="Measure the opening, decide repair or replace, compare three quotes on the same lines and choose between a plan, a card or cash.",
              inside=["Opening and door size sheet", "Repair or replace check", "Quote comparison table", "Finance, card or cash calculator", "Promotional-plan checks", "Lender questions and decision"], body=body_garage),
    headline="Measure the opening, compare three garage door quotes and <em>work out what to finance</em>",
    pitch="A free fillable worksheet for a new garage door: size the opening, choose style and insulation, compare quotes line by line, and decide whether to finance, use a card or pay cash.",
    bullets=["Opening and door size sheet", "Quote comparison on 12 lines", "Opener and extras checklist", "Finance, card or cash decision guide"],
))

def body_siding(d):
    d.section("Measure the house", "Step 1 of 5")
    d.fields([("Wall area to cover (sq ft)", None), ("Number of stories", None), ("Windows and doors (count)", None), ("Gables / dormers (count)", None)])
    d.table(["Item", "Current", "Wanted", "Notes"], ["Material", "Colour / profile", "Insulated backing?", "Trim and soffit", "House wrap / flashing", "Old siding removal", "Gutters or windows to remove"])
    d.callout("Tip", "Measure the house and the headroom before you call. Quotes are for a size and a model, and extras like insulation and windows are priced separately.")

    d.section("Repair or replace?", "Step 2 of 5")
    d.tick_grid(["Storm or hail damage", "Cracked or warped panels", "Rot under siding", "Moisture inside walls", "Fading or peeling", "High energy bills", "Pest damage"])
    d.fields([("Repair quote", None), ("Replacement quote", None), ("Insurance claim filed? (Y/N)", None), ("Age of the current siding", None)])
    d.callout("Check first", "If damage is storm related, file the insurance claim before signing a contract.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Material and brand", "Colour / profile", "Square feet covered", "Trim and soffit", "House wrap and flashing", "Removal of old siding", "Labour", "Deposit and when balance is due", "Install date", "Warranty (product, labour)", "Cash price vs financed price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? What is the minimum amount your plan finances?")

    d.section("Finance, card or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Extras not in the quote (rot repair, trim, permits)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Company plan / store card", "Independent lender", "Card with promotional rate", "Cash / savings"])
    d.h2("If you use a 'no interest if paid in full' offer")
    d.check(["Deferred or waived interest? (circle one in the terms)", "Promotional end date written down", "Monthly amount needed to clear the balance in time", "Automatic payment set up above the minimum", "APR after the promotion known"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Repair only", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/siding-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="siding-quote-financing-worksheet", blog="/blog/siding-companies-that-offer-financing/", pages=6,
    spec=dict(title="Siding Quote and Financing Worksheet", tag="Siding worksheet", kicker="Free worksheet · siding quotes and financing",
              title_lines=["Siding Quote and", "Financing Worksheet"],
              subtitle="Measure wall area, check repair or replace, compare three quotes on the same lines and choose between a plan, your own loan or cash.",
              inside=["Square footage and material sheet", "Repair or replace check", "Quote comparison table", "Finance or cash calculator", "Promotional-plan checks", "Lender questions and decision"], body=body_siding),
    headline="Measure the house, compare three siding quotes and <em>work out what to finance</em>",
    pitch="A free fillable worksheet for new siding: estimate square footage, choose a material, compare quotes line by line, and decide how to pay.",
    bullets=["Square footage and material sheet", "Quote comparison on 12 lines", "Extras and prep checklist", "Plan, own loan or cash decision guide"],
))

def body_kitchen(d):
    d.section("Set the scope", "Step 1 of 5")
    d.fields([("Kitchen size (sq ft)", None), ("Layout change? (Y/N)", None), ("Total budget", None), ("Contingency set aside (10-15%)", None)])
    d.table(["Item", "Current", "Wanted", "Notes"], ["Cabinets", "Countertops", "Backsplash", "Flooring", "Appliances", "Lighting", "Plumbing / gas / electrical changes"])
    d.callout("Tip", "Set the scope and the headroom before you call. Quotes are for a size and a model, and extras like insulation and windows are priced separately.")

    d.section("Minor, major or complete?", "Step 2 of 5")
    d.tick_grid(["Cabinets only (refacing)", "New cabinets", "New counters", "New appliances", "Layout change", "Flooring", "Lighting and electrical"])
    d.fields([("Minor scope quote", None), ("Major scope quote", None), ("Permits needed? (Y/N)", None), ("Age of the current kitchen", None)])
    d.callout("Check first", "Compare a smaller scope, such as cabinet refacing, against full replacement before you decide how much to borrow.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Cabinets (brand, style)", "Countertops (material)", "Appliances included", "Allowances (fixtures, tile)", "Plumbing / electrical work", "Permits", "Labour and contractor fee", "Payment schedule and deposit", "Start and finish dates", "Warranty", "Cash price vs financed price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? What is the minimum amount your plan finances?")

    d.section("Finance, card or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Soft pull?"], ["Company plan / store card", "Independent lender", "Card with promotional rate", "Cash / savings"])
    d.h2("If you use a 'no interest if paid in full' offer")
    d.check(["Deferred or waived interest? (circle one in the terms)", "Promotional end date written down", "Monthly amount needed to clear the balance in time", "Automatic payment set up above the minimum", "APR after the promotion known"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Smaller scope", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/remodel-financing/kitchen/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="kitchen-remodel-quote-financing-worksheet", blog="/blog/kitchen-remodeling-companies-that-offer-financing/", pages=6,
    spec=dict(title="Kitchen Remodel Quote and Financing Worksheet", tag="Kitchen worksheet", kicker="Free worksheet · kitchen quotes and financing",
              title_lines=["Kitchen Remodel Quote and", "Financing Worksheet"],
              subtitle="Set the scope and budget, compare three quotes on the same lines and choose between a plan, your own loan or cash.",
              inside=["Scope and budget sheet", "Minor, major or complete check", "Quote comparison table", "Finance or cash calculator", "Promotional-plan checks", "Lender questions and decision"], body=body_kitchen),
    headline="Set the scope, compare three kitchen quotes and <em>work out what to finance</em>",
    pitch="A free fillable worksheet for a kitchen remodel: set the scope and budget, compare quotes line by line, and decide how to pay.",
    bullets=["Scope and budget sheet", "Quote comparison on 12 lines", "Allowances and change-order checklist", "Plan, own loan or cash decision guide"],
))

def body_pool(d):
    d.section("Set the budget", "Step 1 of 5")
    d.fields([("Pool type (above-ground, vinyl, fiberglass, concrete)", None), ("Total budget", None), ("Contingency set aside (10-15%)", None), ("Monthly payment I can carry", None)])
    d.table(["Item", "Included?", "Estimate", "Notes"], ["Pool shell and install", "Decking or patio", "Fence and safety barrier", "Electrical work", "Heater and equipment", "Cover", "Landscaping", "Permits"])
    d.callout("Tip", "Compare finished pools, not shells. Decking, fence, electrical and equipment are often quoted separately.")

    d.section("Pool type check", "Step 2 of 5")
    d.tick_grid(["Above-ground", "Vinyl liner", "Fiberglass", "Concrete / gunite", "Saltwater system", "Spa or water feature", "Heater"])
    d.fields([("Lot access for equipment? (Y/N)", None), ("HOA or permit approval needed? (Y/N)", None), ("Insurance checked? (Y/N)", None), ("Rock or soil risk discussed? (Y/N)", None)])
    d.callout("Check first", "Ask how change orders, such as rock found during excavation, are priced and approved.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Pool type and size", "Shell and finish", "Decking / patio", "Fence and barrier", "Electrical and equipment", "Permits", "Change-order rules", "Payment schedule and deposit", "Start and finish dates", "Warranty (shell, liner, equipment)", "Cash price vs financed price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Builder's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Running costs to add to the monthly budget")
    d.check(["Chemicals and cleaning", "Pump and heater electricity", "Insurance change", "Liner or equipment replacement fund", "Opening and closing, if seasonal"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the builder paid, and when does my first payment start?", "Does checking my options use a soft or hard credit inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Smaller pool", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/pool-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="pool-builder-quote-financing-worksheet", blog="/blog/pool-companies-that-offer-financing/", pages=6,
    spec=dict(title="Pool Builder Quote and Financing Worksheet", tag="Pool worksheet", kicker="Free worksheet · pool quotes and financing",
              title_lines=["Pool Builder Quote and", "Financing Worksheet"],
              subtitle="Set the budget, compare three builder quotes on the same lines and choose between a builder plan, your own loan or cash.",
              inside=["Budget and scope sheet", "Pool type check", "Quote comparison table", "Finance, equity or cash calculator", "Running-cost checklist", "Lender questions and decision"], body=body_pool),
    headline="Compare three pool quotes and <em>work out how to pay for the build</em>",
    pitch="A free fillable worksheet for a pool project: set the budget, compare builder quotes line by line, and decide between a builder plan, your own loan or cash.",
    bullets=["Budget and scope sheet", "Quote comparison on 12 lines", "Hidden-cost checklist", "Builder plan, own loan or cash decision guide"],
))

def body_landscaping(d):
    d.section("Set the budget", "Step 1 of 5")
    d.fields([("Project (patio, walls, planting, drainage, lighting, other)", None), ("Total budget", None), ("Contingency set aside (10-15%)", None), ("Monthly payment I can carry", None)])
    d.table(["Item", "Included?", "Estimate", "Notes"], ["Design and layout", "Grading and drainage", "Patio or walkways", "Retaining walls", "Irrigation", "Lighting and electrical", "Planting, sod and mulch", "Permits"])
    d.callout("Tip", "Compare finished yards, not partial scopes. Grading, irrigation, lighting and permits are often quoted separately.")

    d.section("Phasing planner", "Step 2 of 5")
    d.tick_grid(["Drainage and grading", "Retaining walls", "Patio or walkways", "Irrigation", "Lighting", "Planting and sod", "Outdoor kitchen or fire pit"])
    d.fields([("Phase 1 (do first) and cost", None), ("Phase 2 and cost", None), ("Phase 3 and cost", None), ("Does the price change if phased? (Y/N)", None)])
    d.callout("Check first", "Fix drainage and grading first: everything built later depends on it. Ask how hidden rock or buried utilities are priced.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and licence #", "Scope in one line", "Grading and drainage", "Hardscape (patio, walls)", "Irrigation and lighting", "Plants and sod", "Permits", "Change-order rules", "Payment schedule", "Warranty on plants and hardscape", "Start and finish dates", "Total price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Company's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Costs to add after the build")
    d.check(["Water bill for new planting and irrigation", "Lawn and bed maintenance", "Seasonal cleanup", "Plant replacement fund", "Lighting and irrigation repairs"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the company paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Smaller first phase", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/landscaping-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="landscaping-quote-financing-worksheet", blog="/blog/landscaping-companies-that-offer-financing/", pages=6,
    spec=dict(title="Landscaping Quote and Financing Worksheet", tag="Landscaping worksheet", kicker="Free worksheet · landscaping quotes and financing",
              title_lines=["Landscaping Quote and", "Financing Worksheet"],
              subtitle="Set the budget, plan the phases, compare three landscaper quotes on the same lines and choose between a company plan, your own loan or cash.",
              inside=["Budget and scope sheet", "Phasing planner", "Quote comparison table", "Finance, equity or cash calculator", "After-build cost checklist", "Lender questions and decision"], body=body_landscaping),
    headline="Compare three landscaping quotes and <em>work out how to pay for the project</em>",
    pitch="A free fillable worksheet for a yard project: set the budget, compare landscaper quotes line by line, and decide between a company plan, your own loan or cash.",
    bullets=["Budget and scope sheet", "Quote comparison on 12 lines", "Phasing planner", "Company plan, own loan or cash decision guide"],
))

def body_hottub(d):
    d.section("Set the budget", "Step 1 of 5")
    d.fields([("Hot tub type (portable, in-ground, swim spa)", None), ("Total budget", None), ("Contingency set aside (10-15%)", None), ("Monthly payment I can carry", None)])
    d.table(["Item", "Included?", "Estimate", "Notes"], ["Hot tub", "Delivery", "Electrical wiring or subpanel", "Concrete pad or reinforced deck", "Cover and lifter", "Steps and privacy screen", "Permits", "Warranty or service plan"])
    d.callout("Tip", "Compare finished installations, not tub prices. Wiring, pad, cover and steps are often quoted separately.")

    d.section("Site and electrical check", "Step 2 of 5")
    d.tick_grid(["Level site chosen", "Pad or deck rated for weight", "Electrician quote", "Permit needed", "HOA approval", "Insurance checked", "Cover lock or fence"])
    d.fields([("Electrical requirement (volts / amps)", None), ("Distance from panel", None), ("Subpanel needed? (Y/N)", None), ("Delivery access checked? (Y/N)", None)])
    d.callout("Check first", "Ask who does the wiring, whether it is permitted and inspected, and whether the quote includes it.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Dealer and contact", "Model and seating", "Tub price", "Delivery and set-up", "Wiring", "Pad or deck", "Cover and steps", "Warranty (shell, equipment)", "Service and support", "Payment schedule", "Delivery date", "Total price"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Dealer's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Running costs to add to the monthly budget")
    d.check(["Electricity", "Chemicals and water testing", "Filters and cover care", "Water changes", "Repairs fund", "Insurance change"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the dealer paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Smaller tub", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/pool-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="hot-tub-quote-financing-worksheet", blog="/blog/hot-tub-financing-how-it-works/", pages=6,
    spec=dict(title="Hot Tub Quote and Financing Worksheet", tag="Hot tub worksheet", kicker="Free worksheet · hot tub quotes and financing",
              title_lines=["Hot Tub Quote and", "Financing Worksheet"],
              subtitle="Set the budget, check the site and wiring, compare three dealer quotes on the same lines and choose between a dealer plan, your own loan or cash.",
              inside=["Budget and scope sheet", "Site and electrical check", "Quote comparison table", "Finance, equity or cash calculator", "Running-cost checklist", "Lender questions and decision"], body=body_hottub),
    headline="Compare three hot tub quotes and <em>work out how to pay for the purchase</em>",
    pitch="A free fillable worksheet for a hot tub purchase: set the budget, compare dealer quotes line by line, and decide between a dealer plan, your own loan or cash.",
    bullets=["Budget and site-prep sheet", "Quote comparison on 12 lines", "Running-cost planner", "Dealer plan, own loan or cash decision guide"],
))


def body_basement(d):
    d.section("Describe the problem", "Step 1 of 5")
    d.fields([("Where does water show up? (floor, wall, corner)", None), ("When? (heavy rain, spring melt, always)", None), ("Basement size (sq ft) and finished? (Y/N)", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Gutters and downspouts checked", "Grading slopes away", "Sump pump present", "Battery backup present", "Cracks in walls or floor", "Musty smell or mold", "Insurance checked", "Photos taken"])
    d.callout("Tip", "Ask each contractor to explain where the water comes from before they name a method or a price.")

    d.section("Scope of work", "Step 2 of 5")
    d.table(["Item", "Included?", "Estimate", "Notes"], ["Inspection report", "Interior drain system", "Exterior excavation and membrane", "Sump pump", "Battery backup", "Vapor barrier", "Crack repair", "Gutter and grading fixes", "Permits", "Clean-up"])
    d.callout("Check first", "If walls are cracked or moving, get a structural opinion before choosing a waterproofing method.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Contractor and contact", "Method proposed", "Total price", "Sump pump and backup", "Drain or membrane detail", "Warranty length", "Warranty transferable? (Y/N)", "Licensed and insured? (Y/N)", "Deposit required", "Payment schedule", "Start date", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings you will put in", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Contractor's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Costs to add after the job")
    d.check(["Sump pump test each season", "Battery replacement", "Dehumidifier running costs", "Water backup insurance endorsement", "Annual contractor check, if warranty requires it"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Phase the work", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/foundation-repair-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="basement-waterproofing-quote-financing-worksheet", blog="/blog/basement-waterproofing-financing/", pages=6,
    spec=dict(title="Basement Waterproofing Quote and Financing Worksheet", tag="Waterproofing worksheet", kicker="Free worksheet · basement waterproofing quotes and financing",
              title_lines=["Basement Waterproofing Quote", "and Financing Worksheet"],
              subtitle="Describe the problem, set the scope, compare three contractor quotes on the same lines and choose between a contractor plan, your own loan, home equity or cash.",
              inside=["Problem and scope sheet", "Quote comparison table", "Warranty and sump-pump checks", "Finance, equity or cash calculator", "After-the-job cost checklist", "Lender questions and decision"], body=body_basement),
    headline="Compare three waterproofing quotes and <em>work out how to pay for the job</em>",
    pitch="A free fillable worksheet for a wet basement: record the problem, compare contractor quotes line by line, and decide between a contractor plan, your own loan, home equity or cash.",
    bullets=["Problem and scope sheet", "Quote comparison on 12 lines", "Warranty and sump-pump checklist", "Contractor plan, own loan or equity decision guide"],
))


def body_insulation(d):
    d.section("Describe the problem", "Step 1 of 5")
    d.fields([("Rooms that are too hot or too cold", None), ("Heating and cooling bill per month", None), ("Home size (sq ft) and age", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Attic checked", "Walls checked", "Crawl space or basement checked", "Air leaks found", "Ice dams in winter", "Drafty doors or windows", "Old insulation damaged or wet", "Photos taken"])
    d.callout("Tip", "Ask each contractor to price the attic, walls and crawl space separately so you can phase the work.")

    d.section("Scope of work", "Step 2 of 5")
    d.table(["Area", "Material and R-value", "Estimate", "Notes"], ["Attic floor", "Attic air sealing", "Walls", "Crawl space or basement", "Ducts", "Rim joist", "Removal of old insulation", "Ventilation fixes"])
    d.callout("Check first", "Seal air leaks before adding insulation so you get the full R-value you pay for.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Contractor and contact", "Insulation type", "R-value reached", "Air sealing included? (Y/N)", "Total price", "Removal of old material", "Warranty (materials, work)", "Licensed and insured? (Y/N)", "Rebates identified", "Deposit required", "Start date", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings and rebates applied", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Contractor's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Savings check")
    d.check(["Estimated monthly energy saving", "Utility rebate checked", "State or local rebate checked", "Payment compared with saving", "Phased option priced"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Phase the work", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="insulation-quote-financing-worksheet", blog="/blog/insulation-financing/", pages=6,
    spec=dict(title="Insulation Quote and Financing Worksheet", tag="Insulation worksheet", kicker="Free worksheet · insulation quotes and financing",
              title_lines=["Insulation Quote and", "Financing Worksheet"],
              subtitle="Describe the problem areas, set the scope, compare three contractor quotes on the same lines and choose between a contractor plan, your own loan, home equity or cash.",
              inside=["Problem areas and scope sheet", "Quote comparison table", "Savings and rebate checks", "Finance, equity or cash calculator", "Phasing option", "Lender questions and decision"], body=body_insulation),
    headline="Compare three insulation quotes and <em>work out how to pay for the upgrade</em>",
    pitch="A free fillable worksheet for an insulation project: record the problem areas, compare contractor quotes line by line, and decide between a contractor plan, your own loan, home equity or cash.",
    bullets=["Problem areas and scope sheet", "Quote comparison on 12 lines", "Rebate and savings checklist", "Contractor plan, own loan or equity decision guide"],
))

def body_tree(d):
    d.section("List the trees", "Step 1 of 5")
    d.fields([("Number of trees and species", None), ("Height and trunk size of each", None), ("Distance to house, wires or fence", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Dead or dying", "Leaning", "Cracked or split", "Over the roof", "Near power lines", "Storm damage", "Roots lifting paving", "Photos taken"])
    d.callout("Tip", "If a tree is on the house, ask for a separate makesafe visit first, then compare quotes for the full removal.")

    d.section("Check insurance first", "Step 2 of 5")
    d.table(["Question", "Answer", "Notes"], ["Did the tree hit a covered structure?", "Was the cause a covered event (wind, lightning)?", "Removal limit on my policy", "My deductible", "Is the tree blocking a driveway or ramp?", "Neighbor's tree? Claim filed?", "Car damaged? (auto policy claim)", "Claim number and adjuster"])
    d.callout("Note", "Many policies pay a limited amount for removal, and removing a tree before it falls is generally not covered. Check your own policy.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and contact", "Trees included", "Stump grinding included? (Y/N)", "Haul-away included? (Y/N)", "Crane or bucket truck", "Total price", "Liability and workers' comp certificates", "Insurer called to confirm? (Y/N)", "City permit and who applies", "Deposit required", "Start date", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Insurance payout and savings applied", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Tree service's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Phasing check")
    d.check(["Most dangerous tree priced alone", "Other trees priced as a second phase", "Payment compared with budget", "Under $1,500? Cash considered"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the tree service paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Phase the work", "Pay cash"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="tree-removal-quote-financing-worksheet", blog="/blog/tree-removal-financing/", pages=6,
    spec=dict(title="Tree Removal Quote and Financing Worksheet", tag="Tree removal worksheet", kicker="Free worksheet · tree service quotes and financing",
              title_lines=["Tree Removal Quote and", "Financing Worksheet"],
              subtitle="List each tree and its risk, check what insurance may pay, compare three tree service quotes on the same lines and choose between a contractor plan, your own loan, home equity or cash.",
              inside=["Tree-by-tree risk sheet", "Insurance check", "Quote comparison table", "Finance, equity or cash calculator", "Phasing option", "Lender questions and decision"], body=body_tree),
    headline="Compare tree service quotes and <em>decide how to pay for the work</em>",
    pitch="A free fillable worksheet for tree work: record each tree and its risk, check what insurance may pay, compare three quotes line by line, and choose between a contractor plan, your own loan, home equity or cash.",
    bullets=["Tree-by-tree risk and scope sheet", "Insurance check before you hire", "Quote comparison on 12 lines", "Contractor plan, own loan or equity decision guide"],
))

def body_addition(d):
    d.section("Scope and budget", "Step 1 of 5")
    d.fields([("What I am adding (room, bath, second story)", None), ("Size in sq ft", None), ("Total budget", None), ("Monthly payment I can carry", None), ("How long I plan to stay", None)])
    d.tick_grid(["Plans or sketch drawn", "Survey and setbacks checked", "HOA rules checked", "Septic or utilities checked", "Photos of current house", "Contingency set aside", "Temporary living costs", "Furniture and finishes budgeted"])
    d.callout("Tip", "Keep 10-15% of the budget as contingency for surprises once walls are open.")

    d.section("Permits and property tax", "Step 2 of 5")
    d.table(["Item", "Answer", "Notes"], ["General construction permit", "Plumbing permit", "Electrical permit", "HVAC permit", "Who pulls the permits?", "Inspections scheduled", "Assessor called about tax effect", "Estimated new yearly tax"])
    d.callout("Note", "Most building departments require permits, and a buyer may later ask for proof of a final inspection.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Contractor and contact", "Design and plans included? (Y/N)", "Permits included? (Y/N)", "Foundation and framing", "Roof, windows and doors", "Electrical, plumbing, HVAC", "Total price", "Payment schedule", "Licensed and insured? (Y/N)", "Start and finish dates", "Warranty", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("How will I pay?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings applied", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Home equity loan", "HELOC", "Cash-out refinance", "Personal loan", "Contractor's lender partner", "Renovation mortgage"])
    d.h2("Risk check")
    d.check(["Payment fits my budget with a 10% buffer", "I understand the home is collateral (if secured)", "Closing costs and fees included", "Prepayment penalty checked"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Are there closing costs or an origination fee?", "Is the loan secured by my home?", "Is there a prepayment penalty?", "How and when are funds released to the contractor?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Phase the project", "Wait and save"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="home-addition-cost-financing-worksheet", blog="/blog/home-addition-financing/", pages=6,
    spec=dict(title="Home Addition Budget and Financing Worksheet", tag="Home addition worksheet", kicker="Free worksheet · home addition budget and financing",
              title_lines=["Home Addition Budget and", "Financing Worksheet"],
              subtitle="Set the scope and budget, track permits and property tax, compare three contractor quotes and choose between a home equity loan, refinance, personal loan or contractor plan.",
              inside=["Scope and budget sheet", "Permit and tax checklist", "Quote comparison table", "Financing options comparison", "Risk check", "Lender questions and decision"], body=body_addition),
    headline="Budget your addition and <em>compare how to pay for it</em>",
    pitch="A free fillable worksheet for a home addition: set the scope and budget, track permits and quotes, and compare a home equity loan, cash-out refinance, personal loan and contractor plan before you commit.",
    bullets=["Scope and budget sheet", "Permit and property tax checklist", "Quote comparison on 12 lines", "Equity, refinance or personal loan decision guide"],
))

def body_driveway(d):
    d.section("Measure and describe the job", "Step 1 of 5")
    d.fields([("Length x width (sq ft)", None), ("Remove old driveway? (Y/N)", None), ("Finish wanted (plain, aggregate, stamped)", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Photos of current driveway", "Drainage problems noted", "Slope and grading checked", "Utilities or trees nearby", "Heavy vehicles use it", "Apron or curb cut involved", "HOA rules checked", "Contingency set aside"])
    d.callout("Tip", "Ask each contractor to price thickness, reinforcement, base and removal as separate lines.")

    d.section("Permits and the apron", "Step 2 of 5")
    d.table(["Item", "Answer", "Notes"], ["City permit needed for apron or curb cut?", "Permit cost", "Who pulls the permit?", "City-licensed contractor required?", "Inspection required before pour?", "Width and setback limits", "Existing apron meets code?", "Permit approved on (date)"])
    d.callout("Note", "Rules vary by city. Confirm with your city or county before you sign.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Contractor and contact", "Thickness and reinforcement", "Base preparation", "Removal and haul-away", "Finish and sealing", "Control joint layout", "Total price", "Permit included? (Y/N)", "Licensed and insured? (Y/N)", "Start date and cure time", "Warranty", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings applied", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Contractor's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Phasing check")
    d.check(["Under $5,000? Cash considered", "Apron and main slab priced separately", "Payment compared with budget", "Sealing and upkeep cost counted"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Phase the work", "Pay cash"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="driveway-quote-financing-worksheet", blog="/blog/concrete-driveway-financing/", pages=6,
    spec=dict(title="Driveway Quote and Financing Worksheet", tag="Driveway worksheet", kicker="Free worksheet · driveway quotes and financing",
              title_lines=["Driveway Quote and", "Financing Worksheet"],
              subtitle="Measure the job, check permits for the apron, compare three contractor quotes on the same lines and choose between a contractor plan, your own loan, home equity or cash.",
              inside=["Measurements and scope sheet", "Permit and apron checklist", "Quote comparison table", "Finance, equity or cash calculator", "Phasing option", "Lender questions and decision"], body=body_driveway),
    headline="Compare driveway quotes and <em>decide how to pay for the pour</em>",
    pitch="A free fillable worksheet for a driveway project: measure the job, check permits, compare three contractor quotes line by line, and decide between a contractor plan, your own loan, home equity or cash.",
    bullets=["Measurements and scope sheet", "Permit and apron checklist", "Quote comparison on 12 lines", "Contractor plan, own loan or equity decision guide"],
))

def body_septic(d):
    d.section("Symptoms and inspection", "Step 1 of 5")
    d.fields([("Age of system and last pumping date", None), ("Inspection findings (summary)", None), ("Bedrooms and household size", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Slow drains", "Gurgling pipes", "Odors near tank or field", "Spongy green grass over field", "Standing water in yard", "Backups indoors", "Inspection report in writing", "As-built drawing located"])
    d.callout("Tip", "Ask for the inspection findings in writing, and what a repair would cost compared with replacement.")

    d.section("Assistance programs", "Step 2 of 5")
    d.table(["Program", "Contact", "Eligibility", "Notes"], ["County or health department program", "State septic loan or grant", "Federal rural program (USDA)", "Nonprofit or community lender", "Town betterment loan", "Extension office list checked"])
    d.callout("Note", "Programs, income limits and funding change. Confirm directly with each program before relying on it.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Contractor and contact", "System type recommended", "Soil test and design included? (Y/N)", "Permit included? (Y/N)", "Tank and drain field", "Excavation and restoration", "Total price", "Repair option priced? (Y/N)", "Licensed and insured? (Y/N)", "Start date and duration", "Warranty", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("How will I pay?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings or grants applied", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Assistance program loan", "Home equity loan / HELOC", "Own unsecured loan", "Contractor's lender partner"])
    d.h2("Risk check")
    d.check(["Payment fits my budget with a 10% buffer", "Assistance programs checked first", "Closing costs and fees included", "Prepayment penalty checked"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is the loan secured by my home?", "Is there a prepayment penalty?", "When is the contractor paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Repair instead", "Apply for assistance"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="septic-replacement-financing-worksheet", blog="/blog/septic-system-financing/", pages=6,
    spec=dict(title="Septic Repair and Financing Worksheet", tag="Septic worksheet", kicker="Free worksheet · septic repair and financing",
              title_lines=["Septic Repair and", "Financing Worksheet"],
              subtitle="Log symptoms and inspection results, check assistance programs, compare three contractor quotes on the same lines and choose between an assistance loan, contractor plan, your own loan or home equity.",
              inside=["Symptoms and inspection log", "Assistance program checklist", "Quote comparison table", "Financing options comparison", "Risk check", "Lender questions and decision"], body=body_septic),
    headline="Plan your septic repair and <em>compare how to pay for it</em>",
    pitch="A free fillable worksheet for septic work: record symptoms and inspection results, check assistance programs, compare three contractor quotes line by line, and decide between an assistance loan, contractor plan, your own loan or home equity.",
    bullets=["Symptoms and inspection log", "Assistance program checklist", "Quote comparison on 12 lines", "Assistance, own loan or equity decision guide"],
))

def body_painting(d):
    d.section("Rooms and surfaces", "Step 1 of 5")
    d.fields([("Interior, exterior or both", None), ("Home size and stories", None), ("Year home was built", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Walls", "Ceilings", "Trim and doors", "Cabinets", "Siding or stucco", "Fascia and soffit", "Garage door", "Photos taken"])
    d.callout("Tip", "Ask each painter to price prep, paint and trim as separate lines, and to state the number of coats.")

    d.section("Prep and lead-safe check", "Step 2 of 5")
    d.table(["Item", "Answer", "Notes"], ["Home built before 1978?", "Painter lead-safe certified?", "Certification number", "Scraping and sanding needed", "Caulking and wood repair", "Pressure washing", "Primer needed", "Furniture and landscaping protection"])
    d.callout("Note", "In pre-1978 homes, paid painters who disturb paint must be EPA lead-safe certified.")

    d.section("Quote comparison", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Painter and contact", "Surfaces included", "Prep included", "Paint brand and product line", "Number of coats", "Trim and doors", "Total price", "Lead-safe certified? (Y/N)", "Licensed and insured? (Y/N)", "Start date and duration", "Warranty", "Finance offered"])
    d.callout("Ask", "Is the price the same for cash, my own lender and your plan? Who is the lender?")

    d.section("Finance, equity or cash?", "Step 4 of 5")
    d.calc([("A", "Chosen quote", None, False), ("B", "Contingency and extras (10-15% of budget)", None, False), ("C", "Savings applied", None, False), ("D", "Amount to finance  =  A + B - C", None, True)])
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Painter's lender partner", "Own unsecured loan", "Home equity loan / HELOC", "Cash / savings"])
    d.h2("Phasing check")
    d.check(["Under $3,000? Cash considered", "Room by room or side by side plan", "Payment compared with budget", "Repairs priced before paint"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["What is the APR including fees, and is the rate fixed?", "Is there an origination fee, and is it deducted from the loan?", "Is any promotional period deferred interest or waived interest?", "Is there a prepayment penalty?", "When is the painter paid, and when does my first payment start?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Phase the work", "Pay cash"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="painting-quote-financing-worksheet", blog="/blog/painting-companies-that-offer-financing/", pages=6,
    spec=dict(title="Painting Quote and Financing Worksheet", tag="Painting worksheet", kicker="Free worksheet · painting quotes and financing",
              title_lines=["Painting Quote and", "Financing Worksheet"],
              subtitle="List the rooms and surfaces, check prep and lead-safe needs, compare three painter quotes on the same lines and choose between a contractor plan, your own loan or cash.",
              inside=["Rooms and surfaces scope sheet", "Prep and lead-safe checklist", "Quote comparison table", "Finance, equity or cash calculator", "Phasing option", "Lender questions and decision"], body=body_painting),
    headline="Compare painting quotes and <em>decide how to pay for the job</em>",
    pitch="A free fillable worksheet for a painting project: list the rooms or surfaces, check lead-safe and prep needs, compare three painter quotes line by line, and decide between a contractor plan, your own loan or cash.",
    bullets=["Rooms and surfaces scope sheet", "Prep and lead-safe checklist", "Quote comparison on 12 lines", "Contractor plan, own loan or cash decision guide"],
))

def body_adu(d):
    d.section("ADU type and scope", "Step 1 of 5")
    d.fields([("ADU type (garage, basement, attached, detached, above-garage, junior)", None), ("Planned square footage", None), ("Use (family, rental, both)", None), ("Total budget", None), ("Monthly payment I can carry", None)])
    d.tick_grid(["Zoning allows an ADU", "Permit path confirmed", "Utilities located", "Parking rules checked", "HOA rules checked", "Insurer to be notified"])
    d.callout("Tip", "Confirm the unit is legal and permitted before you apply. A lender can only finance what local rules allow.")

    d.section("Cost budget", "Step 2 of 5")
    d.table(["Item", "Estimate", "Notes"], ["Design and plans", "Permits and fees", "Site work and utilities", "Foundation or structure", "Framing, roof and windows", "Plumbing and electrical", "Kitchen and bath", "Appliances and finishes", "Contingency (10-15%)"])
    d.calc([("A", "Hard costs", None, False), ("B", "Soft costs", None, False), ("C", "Contingency", None, False), ("D", "Total budget  =  A + B + C", None, True)])

    d.section("Compare three bids", "Step 3 of 5")
    d.table(["Line", "Bid 1", "Bid 2", "Bid 3"], ["Builder and contact", "Scope and square feet", "Design included?", "Permits included?", "Utility connections", "Appliances included?", "Total price", "Payment milestones", "Licensed and insured? (Y/N)", "ADU projects completed", "Schedule", "Warranty"])
    d.callout("Ask", "What does the bid leave out? Trenching, appliances, design and permit fees are common gaps.")

    d.section("Loan comparison", "Step 4 of 5")
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Rate fixed?"], ["Home equity loan", "HELOC", "Renovation mortgage (HomeStyle / CHOICE / 203k)", "Construction loan", "Unsecured personal loan"])
    d.h2("Rental check")
    d.calc([("A", "Realistic monthly rent", None, False), ("B", "Monthly loan payment", None, False), ("C", "Tax, insurance and upkeep", None, False), ("D", "Monthly gap  =  B + C - A", None, True)])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["Does this loan fund an ADU, and must it be permitted before closing?", "APR including fees, and is it fixed or variable?", "How are funds released: lump sum, draws or inspections?", "Any origination fee, closing cost or prepayment penalty?", "If refinancing, how does the rate compare with my current mortgage?", "Does checking my options use a soft or hard inquiry?"])
    d.tick_grid(["Bid 1", "Bid 2", "Bid 3", "Equity loan", "Renovation loan", "Construction loan"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="adu-cost-financing-worksheet", blog="/blog/adu-financing/", pages=6,
    spec=dict(title="ADU Cost and Financing Worksheet", tag="ADU worksheet", kicker="Free worksheet · ADU cost and financing",
              title_lines=["ADU Cost and", "Financing Worksheet"],
              subtitle="Pick the ADU type, build a hard and soft cost budget, compare three builder bids and weigh equity, renovation and construction loans side by side.",
              inside=["ADU type and scope sheet", "Hard and soft cost budget", "Three-bid comparison table", "Loan comparison", "Rental check", "Lender questions and decision"], body=body_adu),
    headline="Budget your ADU and <em>compare how to pay for it</em>",
    pitch="A free fillable worksheet for an accessory dwelling unit: pick the ADU type, build a hard and soft cost budget, compare three builder bids line by line, and weigh equity, renovation and construction loans side by side.",
    bullets=["ADU type and scope sheet", "Hard and soft cost budget", "Three-bid comparison on 12 lines", "Loan comparison and rental check"],
))

def body_mold(d):
    d.section("Affected areas and moisture source", "Step 1 of 5")
    d.fields([("Where mold was found", None), ("Estimated square feet affected", None), ("Date first noticed", None), ("Suspected moisture source", None), ("Total budget", None)])
    d.tick_grid(["Photos taken", "Leak or source located", "Source repaired or quoted", "Area dried within 24-48 hrs", "Insurer contacted", "Sewage or flood involved"])
    d.callout("Tip", "The EPA says mold will most likely come back if the water problem is not fixed. Quote the source repair too.")

    d.section("Insurance check", "Step 2 of 5")
    d.table(["Question", "Answer", "Notes"], ["Cause: sudden event or gradual leak?", "Policy covers the cause?", "Mold limit or sub-limit", "Deductible", "Flood policy in place?", "Claim number", "Adjuster contact"])
    d.calc([("A", "Total expected cost", None, False), ("B", "Insurance payout expected", None, False), ("C", "Deductible", None, False), ("D", "Balance to cover  =  A - B + C", None, True)])

    d.section("Compare three quotes", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and contact", "Area and method", "Containment included?", "Materials removed", "Repairs and rebuild included?", "Source repair included?", "Total price", "Experience and references", "Licensed and insured? (Y/N)", "Start date and duration", "Warranty", "Finance offered"])
    d.callout("Ask", "How will you contain the area, and how will you tell me the job is finished?")

    d.section("How to pay the balance", "Step 4 of 5")
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Funds in (days)"], ["Savings", "Own unsecured loan", "Home equity loan / HELOC", "Company lender plan", "Insurance payout"])
    d.h2("Speed check")
    d.check(["Work can start within days", "Loan funds fast enough", "Deposit amount confirmed", "Payout timing known"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["APR including fees, and is it fixed?", "How quickly can the loan fund?", "Any origination fee deducted from the loan?", "Any deferred interest promotion?", "Prepayment penalty if insurance pays later?", "Soft or hard inquiry to check options?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Savings", "Personal loan", "Equity loan"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="mold-remediation-quote-financing-worksheet", blog="/blog/mold-remediation-financing/", pages=6,
    spec=dict(title="Mold Remediation Quote and Financing Worksheet", tag="Mold worksheet", kicker="Free worksheet · mold quotes and financing",
              title_lines=["Mold Remediation Quote", "and Financing Worksheet"],
              subtitle="Log the affected areas and moisture source, check what insurance may pay, compare three remediation quotes and plan how to cover the balance.",
              inside=["Areas and moisture source log", "Insurance coverage check", "Quote comparison table", "Balance calculator", "Speed check", "Lender questions and decision"], body=body_mold),
    headline="Compare mold remediation quotes and <em>plan how to pay</em>",
    pitch="A free fillable worksheet for a mold problem: record the affected areas and moisture source, check what your insurance may pay, compare three remediation quotes line by line, and decide how to cover the balance.",
    bullets=["Affected areas and moisture source log", "Insurance coverage check", "Quote comparison on 12 lines", "Pay-the-balance decision guide"],
))


def body_stair(d):
    d.section("Staircase and needs", "Step 1 of 5")
    d.fields([("Staircase type (straight / curved / outdoor)", None), ("Number of steps and landings", None), ("Who will use the lift", None), ("Needed by (date)", None), ("Total budget", None)])
    d.tick_grid(["In-home survey booked", "Doctor's letter requested", "Stairs measured", "Power outlet nearby", "Battery backup wanted", "Folding rail or seat needed"])
    d.callout("Tip", "Curved rails are built to your exact stairs, so insist on an in-home measurement before you pay a deposit.")

    d.section("Funding sources check", "Step 2 of 5")
    d.table(["Source", "Eligible? (Y/N)", "Amount", "Contact / notes"], ["Medicare Advantage home benefit", "State Medicaid waiver", "Area Agency on Aging", "VA grant (SAH / SHA)", "Nonprofit or local program", "Employer or family help"])
    d.calc([("A", "Total expected cost", None, False), ("B", "Outside help expected", None, False), ("C", "Estimated tax benefit (ask a pro)", None, False), ("D", "Balance to cover  =  A - B", None, True)])

    d.section("Compare three quotes", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and contact", "Lift model and type", "Rail length / curves", "Installation included?", "Power / battery backup", "Optional features", "Total price", "Warranty (parts and labor)", "Service and repair terms", "Delivery and install date", "Used or new", "Finance offered"])
    d.callout("Ask", "What happens if the rail does not fit, and who services the lift after the warranty?")

    d.section("How to pay the balance", "Step 4 of 5")
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Funds in (days)"], ["Savings", "Own unsecured loan", "Home equity loan / HELOC", "Dealer lender plan", "Rental"])
    d.h2("Fit check")
    d.check(["Monthly payment fits my budget", "Funding timing matches install date", "Deposit amount confirmed", "Benefit approval received first"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["APR including fees, and is it fixed?", "Any origination fee deducted from the loan?", "Any deferred interest promotion?", "Prepayment penalty if a grant pays later?", "Soft or hard inquiry to check options?", "How fast does the loan fund?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Savings", "Personal loan", "Equity loan"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="stair-lift-quote-financing-worksheet", blog="/blog/stair-lift-financing/", pages=6,
    spec=dict(title="Stair Lift Quote and Financing Worksheet", tag="Stair lift worksheet", kicker="Free worksheet · stair lift quotes and financing",
              title_lines=["Stair Lift Quote", "and Financing Worksheet"],
              subtitle="Record your staircase and needs, check every funding source that may help, compare three dealer quotes and plan how to cover the balance.",
              inside=["Staircase and needs checklist", "Funding sources check", "Quote comparison table", "Balance calculator", "Fit check", "Lender questions and decision"], body=body_stair),
    headline="Compare stair lift quotes and <em>find help paying</em>",
    pitch="A free fillable worksheet for a stair lift purchase: record your staircase and needs, check every funding source that may help, compare three dealer quotes line by line, and decide how to cover the balance.",
    bullets=["Staircase and needs checklist", "Funding sources check", "Quote comparison on 12 lines", "Pay-the-balance decision guide"],
))


def body_pergola(d):
    d.section("Size, material and site", "Step 1 of 5")
    d.fields([("Location (patio, yard, attached)", None), ("Size (length x width, sq ft)", None), ("Material (wood / aluminum / vinyl / fiberglass)", None), ("Roof type (open / fixed / motorized)", None), ("Total budget", None)])
    d.tick_grid(["Slab or footings needed", "Electrical for lights or fan", "Attached to the house", "Drainage checked", "Wind and snow load asked", "Photos of the site taken"])
    d.callout("Tip", "Materials make up most of the cost, so compare the same material and size across every quote.")

    d.section("Permit and HOA check", "Step 2 of 5")
    d.table(["Question", "Answer", "Who to ask"], ["Building permit needed?", "Electrical permit needed?", "HOA approval needed?", "Height and size limits", "Setback from property line", "Who pulls the permit?", "Inspection required?"])
    d.calc([("A", "Structure and install price", None, False), ("B", "Slab, footings and site work", None, False), ("C", "Electrical, permit and HOA fees", None, False), ("D", "Total project cost  =  A + B + C", None, True)])

    d.section("Compare three quotes", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and contact", "Material and size", "Roof type", "Footings / slab included?", "Electrical included?", "Permit handled by", "Total price", "Frame warranty", "Motor / controls warranty", "Start date and duration", "Engineered for local loads?", "Finance offered"])
    d.callout("Ask", "Who pulls the permit, and is the structure engineered for our wind and snow loads?")

    d.section("How to pay the balance", "Step 4 of 5")
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Secured by home?"], ["Savings", "Own unsecured loan", "Home equity loan / HELOC", "Installer lender plan", "Phase the project"])
    d.h2("Fit check")
    d.check(["Monthly payment fits my budget", "Loan term not longer than the structure's life", "Deposit amount confirmed", "Permit approved before work starts"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["APR including fees, and is it fixed?", "Any origination fee deducted from the loan?", "Any deferred interest promotion?", "Prepayment penalty?", "Soft or hard inquiry to check options?", "What if I miss payments on a secured loan?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Savings", "Personal loan", "Equity loan"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="pergola-quote-financing-worksheet", blog="/blog/pergola-financing/", pages=6,
    spec=dict(title="Pergola Quote and Financing Worksheet", tag="Pergola worksheet", kicker="Free worksheet · pergola quotes and financing",
              title_lines=["Pergola Quote", "and Financing Worksheet"],
              subtitle="Record the size, material and site details, run the permit and HOA checks, compare three installer quotes and plan how to pay.",
              inside=["Size, material and site checklist", "Permit and HOA check", "Quote comparison table", "Project cost calculator", "Fit check", "Lender questions and decision"], body=body_pergola),
    headline="Compare pergola quotes and <em>plan the payment</em>",
    pitch="A free fillable worksheet for a pergola project: record the size, material and site details, run the permit and HOA checks, compare three installer quotes line by line, and decide how to pay.",
    bullets=["Size, material and site checklist", "Permit and HOA check", "Quote comparison on 12 lines", "Pay-the-balance decision guide"],
))


def body_ev(d):
    d.section("Panel and wiring run", "Step 1 of 5")
    d.fields([("Charger location (garage, driveway)", None), ("Distance from panel (feet)", None), ("Panel size (amps) and open slots", None), ("Vehicle and charging speed needed", None), ("Total budget", None)])
    d.tick_grid(["Panel photo taken", "Load calculation requested", "Dedicated circuit needed", "Hardwired or plug-in (NEMA 14-50)", "Wi-Fi or smart features wanted", "Trenching or conduit run needed"])
    d.callout("Tip", "Distance from the panel and panel capacity are the two biggest cost drivers. Ask for a written load calculation.")

    d.section("Permit and incentive check", "Step 2 of 5")
    d.table(["Question", "Answer", "Who to ask"], ["Permit required and fee", "Who pulls the permit?", "Inspection required?", "Utility rebate available?", "Pre-approval needed for rebate?", "State incentive available?", "Time-of-use rate plan"])
    d.calc([("A", "Charger hardware", None, False), ("B", "Installation and permit", None, False), ("C", "Panel upgrade (if needed)", None, False), ("D", "Rebates and incentives", None, False), ("E", "Balance to cover  =  A + B + C - D", None, True)])

    d.section("Compare three quotes", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Electrician and license no.", "Charger model supplied", "Wiring run length", "Panel work included?", "Permit and inspection included?", "Load calculation provided?", "Total price", "Labor warranty", "Hardware warranty", "Start date and duration", "Insured? (Y/N)", "Finance offered"])
    d.callout("Ask", "Is the load calculation in writing, and does the quote include the permit and inspection?")

    d.section("How to pay the balance", "Step 4 of 5")
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Minimum loan"], ["Savings", "Own unsecured loan", "Home equity loan / HELOC", "Electrician lender plan", "Utility rebate"])
    d.h2("Fit check")
    d.check(["Interest cost is worth it for this size of job", "Rebate pre-approval handled first", "Deposit amount confirmed", "Permit approved before work starts"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["APR including fees, and is it fixed?", "Any origination fee deducted from the loan?", "Any deferred interest promotion?", "Prepayment penalty?", "Soft or hard inquiry to check options?", "Minimum loan amount?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Savings", "Personal loan", "Equity loan"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="ev-charger-quote-financing-worksheet", blog="/blog/ev-charger-financing/", pages=6,
    spec=dict(title="EV Charger Installation Quote and Financing Worksheet", tag="EV charger worksheet", kicker="Free worksheet · EV charger quotes and financing",
              title_lines=["EV Charger Quote", "and Financing Worksheet"],
              subtitle="Check your panel and wiring run, log permit and incentive questions, compare three electrician quotes and plan how to pay.",
              inside=["Panel and wiring run checklist", "Permit and incentive check", "Quote comparison table", "Balance calculator", "Fit check", "Lender questions and decision"], body=body_ev),
    headline="Compare EV charger quotes and <em>plan the payment</em>",
    pitch="A free fillable worksheet for a home EV charger project: check your panel and wiring run, log permit and incentive questions, compare three electrician quotes line by line, and decide how to pay.",
    bullets=["Panel and wiring run checklist", "Permit and incentive check", "Quote comparison on 12 lines", "Pay-the-balance decision guide"],
))


def body_termite(d):
    d.section("Signs and affected areas", "Step 1 of 5")
    d.fields([("Where signs were found", None), ("Type of signs (mud tubes, swarmers, damaged wood)", None), ("Date first noticed", None), ("Home size (sq ft)", None), ("Total budget", None)])
    d.tick_grid(["Photos taken", "Moisture source checked", "Crawl space inspected", "Attic inspected", "Existing termite bond checked", "Damage assessment requested"])
    d.callout("Tip", "Treatment stops the termites but does not repair damage. Ask for a written damage assessment and separate repair quotes.")

    d.section("Treatment method comparison", "Step 2 of 5")
    d.table(["Method", "Suits", "Price quoted", "Warranty"], ["Liquid barrier treatment", "Bait stations", "Tenting (fumigation)", "Heat treatment", "Spot treatment"])
    d.calc([("A", "Treatment cost", None, False), ("B", "Damage repair estimate", None, False), ("C", "Re-inspection or bond fee", None, False), ("D", "Total project cost  =  A + B + C", None, True)])

    d.section("Compare three quotes", "Step 3 of 5")
    d.table(["Line", "Quote 1", "Quote 2", "Quote 3"], ["Company and license no.", "Method recommended", "Areas treated", "Inspection included?", "Damage assessment in writing?", "Repairs included?", "Total price", "Warranty or bond terms", "Re-inspection schedule", "Start date and duration", "Insured? (Y/N)", "Finance offered"])
    d.callout("Ask", "What does the warranty or bond cover, and does it include repair of new damage?")

    d.section("How to pay the balance", "Step 4 of 5")
    d.table(["Option", "APR incl. fees", "Term", "Monthly", "Total repaid", "Funds in (days)"], ["Savings", "Own unsecured loan", "Home equity loan / HELOC", "Company lender plan", "Phase the repairs"])
    d.h2("Speed check")
    d.check(["Treatment can start within days", "Loan funds fast enough", "Deposit amount confirmed", "Repairs scheduled separately"])

    d.section("Questions and decision", "Step 5 of 5")
    d.check(["APR including fees, and is it fixed?", "How quickly can the loan fund?", "Any origination fee deducted from the loan?", "Any deferred interest promotion?", "Prepayment penalty?", "Soft or hard inquiry to check options?"])
    d.tick_grid(["Quote 1", "Quote 2", "Quote 3", "Savings", "Personal loan", "Equity loan"])
    d.multi("Decision, dates and notes", 56)
    d.cta("Ready to compare financing?", "alelitefinancing.com/home-improvement-financing/ reaches lenders who fund home projects in your state, soft-inquiry options first. Or call (888) 968-0079.")

RESOURCES.append(dict(
    slug="termite-treatment-quote-financing-worksheet", blog="/blog/termite-treatment-financing/", pages=6,
    spec=dict(title="Termite Treatment and Repair Quote Worksheet", tag="Termite worksheet", kicker="Free worksheet · termite quotes and financing",
              title_lines=["Termite Treatment and", "Repair Quote Worksheet"],
              subtitle="Log the signs and affected areas, compare treatment methods and three company quotes, and plan how to pay for treatment and repairs.",
              inside=["Signs and affected areas log", "Treatment method comparison", "Quote comparison table", "Project cost calculator", "Speed check", "Lender questions and decision"], body=body_termite),
    headline="Compare termite quotes and <em>plan how to pay</em>",
    pitch="A free fillable worksheet for a termite problem: log the signs and areas affected, compare treatment methods and three company quotes line by line, plan the repair budget, and decide how to pay.",
    bullets=["Signs and affected areas log", "Treatment method comparison", "Quote comparison on 12 lines", "Pay-the-balance decision guide"],
))
