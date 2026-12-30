"""October 2026 re-audit pass.

1. Competitor-gap content on money pages (government-backed loans, cash-out refinance, PACE risk,
   contractor vetting) - topics NerdWallet, LendEDU, BadCredit.org and Bob Vila cover and we didn't.
2. "Sources and further reading" block on every content page, citing primary sources only
   (.gov agencies and the trade press already cited on the site). Injected by build.py.
3. Internal links for weakly linked pages (tools hub, garage door, commercial roof, roof repair,
   contractor trade pages).
Facts here were checked against the linked primary sources on 2026-10-22.
"""

S = {
    "hud_title1": ("HUD: FHA Title I property improvement loans", "https://www.hud.gov/program_offices/housing/sfh/title/title-i"),
    "hud_203k": ("HUD: FHA 203(k) rehabilitation mortgage", "https://www.hud.gov/program_offices/housing/sfh/203k"),
    "usda_504": ("USDA Rural Development: Section 504 home repair loans and grants", "https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-repair-loans-grants"),
    "doe_wap": ("U.S. Department of Energy: how to apply for weatherization assistance", "https://www.energy.gov/scep/wap/how-apply-weatherization-assistance"),
    "cfpb_pace_rule": ("CFPB: residential PACE financing rule", "https://www.consumerfinance.gov/rules-policy/final-rules/residential-property-assessed-clean-energy-financing-regulation-z/"),
    "cfpb_pace_report": ("CFPB: PACE financing and consumer outcomes", "https://www.consumerfinance.gov/about-us/newsroom/cfpb-proposes-new-consumer-protections-for-homeowners-seeking-clean-energy-financing"),
    "ftc_contractor": ("FTC: hiring a contractor", "https://consumer.ftc.gov/articles/hiring-contractor"),
    "acr": ("AnnualCreditReport.com: free credit reports (official site)", "https://www.annualcreditreport.com/"),
    "irs_obbb": ("IRS: FAQs on sections 25C, 25D, 30C and others under Public Law 119-21 (One Big Beautiful Bill)", "https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb"),
    "irs_946": ("IRS Publication 946: how to depreciate property", "https://www.irs.gov/publications/p946"),
    "irs_2290": ("IRS Form 2290: heavy highway vehicle use tax", "https://www.irs.gov/forms-pubs/about-form-2290"),
    "sba_loans": ("U.S. Small Business Administration: loans", "https://www.sba.gov/funding-programs/loans"),
    "noaa_spc": ("NOAA Storm Prediction Center: severe weather reports", "https://www.spc.noaa.gov/"),
    "claims": ("Claims Journal: 2025 hail claim payouts by state", "https://www.claimsjournal.com/news/national/2026/04/23/337102.htm"),
    "trane_fin": ("Trane: residential financing", "https://www.trane.com/residential/en/pricing/financing/"),
    "carrier_fin": ("Carrier: HVAC financing", "https://www.carrier.com/us/en/residential/homeowner-resources/financing/"),
    "angi_reface": ("Angi: refacing vs replacing kitchen cabinets, cost guide vs replacing kitchen cabinets", "https://www.angi.com/articles/reface-cabinets-or-replace-them.htm"),
    "ha_landscape": ("HomeAdvisor: cost to install landscaping", "https://homeadvisor.com/cost/landscape/install-landscaping"),
    "angi_hardscape": ("Angi: hardscaping cost", "https://angi.com/articles/what-rule-thumb-labor-cost-vs-material-cost-hardscape-projects.htm"),
    "angi_retaining": ("Angi: retaining wall cost", "https://angi.com/articles/how-much-does-it-cost-build-retaining-wall.htm"),
    "angi_hottub_wiring": ("Angi: hot tub wiring cost", "https://angi.com/articles/electrician-install-220-wiring-hot-tub-20-breaker-box.htm"),
    "angi_hottub_run": ("Angi: cost to run a hot tub", "https://www.angi.com/articles/cost-to-run-a-hot-tub.htm"),
    "angi_swimspa": ("Angi: swim spa cost", "https://www.angi.com/articles/swim-spa-cost.htm"),
    "angi_inground_tub": ("Angi: in-ground hot tub cost", "https://www.angi.com/articles/in-ground-hot-tub-cost.htm"),
    "angi_basement": ("Angi: basement waterproofing cost", "https://www.angi.com/articles/how-much-does-basement-waterproofing-cost.htm"),
    "fema_basement": ("FEMA: what flood insurance covers in a basement", "https://www.fema.gov/fact-sheet/what-does-flood-insurance-cover-basement"),
    "wa_oic_flood": ("Washington OIC: flood insurance", "https://www.insurance.wa.gov/insurance-resources/natural-disasters/disaster-preparedness/flood-insurance"),
    "mass_flood": ("Mass.gov: is my flood damage covered?", "https://www.mass.gov/info-details/is-my-flood-damage-covered"),
    "angi_tree": ("Angi: tree removal cost", "https://angi.com/articles/how-much-does-tree-removal-cost.htm"),
    "thumbtack_tree": ("Thumbtack: cost to remove a tree", "https://www.thumbtack.com/p/cost-to-remove-tree"),
    "lawnlove_tree": ("LawnLove: tree removal cost", "https://lawnlove.com/blog/tree-removal-cost/"),
    "md_tree": ("Maryland Insurance Administration: what to do if a tree falls on your property", "https://insurance.maryland.gov/Consumer/Pages/fallen-tree.aspx"),
    "ia_tree": ("Iowa Insurance Division: tree damage and insurance", "https://iid.iowa.gov/consumer-connection/2025-08-01/august-consumer-connection-tree-damage-and-insurance"),
    "geico_tree": ("GEICO: does homeowners insurance cover tree removal?", "https://www.geico.com/information/aboutinsurance/homeowners/does-homeowners-insurance-cover-tree-removal/"),
    "uga_tree": ("UGA Cooperative Extension: hiring a tree care service", "https://fieldreport.caes.uga.edu/publications/C1098/hiring-a-tree-care-service/"),
    "vt_arborist": ("Virginia Tech Extension: hiring an arborist", "https://pubs.ext.vt.edu/ANR/ANR-131/ANR-131.html"),
    "angi_add": ("Angi: home addition cost", "https://www.angi.com/articles/how-much-do-home-additions-cost.htm"),
    "angi_add_room": ("Angi: room addition cost breakdown", "https://angi.com/articles/how-much-does-it-cost-add-room.htm"),
    "bankrate_add": ("Bankrate: home addition cost and financing", "https://www.bankrate.com/loans/home-improvement/home-addition-cost"),
    "fixr_add": ("Fixr: home addition cost", "https://www.fixr.com/costs/frame-addition"),
    "angi_add_permit": ("Angi: permits needed for a home addition", "https://angi.com/articles/what-permits-do-i-need-home-additions.htm"),
    "evans_add": ("City of Evans, CO: additions building guide", "https://evanscolorado.gov/media/bsvnuh5k/additions_building_guide.pdf"),
    "sf_assessor": ("San Francisco Assessor: new construction and remodel", "https://sf.gov/information--learn-about-new-construction-remodel-and-repair"),
    "ris_add_tax": ("RISMedia: how an addition affects property taxes", "https://www.rismedia.com/?p=185803"),
    "chase_reno": ("Chase: how to finance a renovation", "https://www.chase.com/personal/mortgage/education/financing-a-home/how-to-finance-house-renovation"),
    "angi_drive": ("Angi: concrete driveway cost", "https://angi.com/articles/how-much-does-concrete-driveway-cost.htm"),
    "thumbtack_drive": ("Thumbtack: concrete driveway cost", "https://www.thumbtack.com/p/concrete-driveway-cost"),
    "homeguide_drive": ("HomeGuide: concrete driveway cost", "https://homeguide.com/costs/concrete-driveway-cost"),
    "nerdwallet_drive": ("NerdWallet: asphalt vs concrete driveway cost", "https://www.nerdwallet.com/article/mortgages/asphalt-vs-concrete-driveway"),
    "angi_drive_thick": ("Angi: concrete driveway thickness", "https://www.angi.com/articles/thickness-of-concrete-driveway.htm"),
    "pca_drive": ("Portland Cement Association: concrete driveways", "https://cement.org/cement-concrete/paving/buildings-structures/concrete-homes/products/driveways"),
    "cn_drive": ("Concrete Network: driveway construction essentials", "https://www.concretenetwork.com/concrete/concrete_driveways/basics.html"),
    "nola_drive": ("City of New Orleans: driveway or curb cut permit", "https://nola.gov/driveway-curb-cut-permit/"),
    "bloomington_drive": ("City of Bloomington MN: driveway permitting", "https://bloomingtonmn.gov/eng/driveway-permitting"),
    "ofallon_drive": ("City of O'Fallon MO: driveway permits", "https://ofallon.mo.us/driveway-permits"),
    "gr_drive": ("City of Grand Rapids: apply for a driveway permit", "https://www.grandrapidsmi.gov/Services/Apply-for-a-Driveway-Permit"),
    "bv_apron": ("Bob Vila: driveway apron", "https://www.bobvila.com/articles/driveway-apron/"),
    "atb_joints": ("Ask the Builder: control joints", "https://www.askthebuilder.com/install-concrete-with-control-joints/"),
    "angi_septic": ("Angi: septic system cost", "https://angi.com/articles/what-does-it-cost-install-septic-system.htm"),
    "angi_septic_field": ("Angi: septic tank and drain field replacement cost", "https://www.angi.com/articles/how-much-new-drain-fields-foot.htm"),
    "angi_septic_repair": ("Angi: septic tank repair cost", "https://angi.com/articles/how-much-does-repairing-septic-tank-cost.htm"),
    "angi_septic_permit": ("Angi: concrete septic tank price and permits", "https://angi.com/articles/concrete-septic-tank-price.htm"),
    "angi_cesspool": ("Angi: converting a cesspool to septic", "https://angi.com/articles/converting-cesspool-to-septic-cost.htm"),
    "bv_septic": ("Bob Vila: cost to replace septic tank and drain field", "https://www.bobvila.com/articles/cost-to-replace-septic-tank-and-drainfield/"),
    "wtop_septic": ("WTOP: cost of a septic tank or system", "https://wtop.com/news/2026/06/how-much-does-a-septic-tank-or-septic-system-cost-in-2024/"),
    "epa_septic_fund": ("EPA: funding for septic systems", "https://epa.gov/septic/funding-septic-systems"),
    "epa_septic_care": ("EPA: how to care for your septic system", "https://www.epa.gov/septic/how-care-your-septic-system"),
    "epa_septic_faq": ("EPA: septic system frequent questions", "https://www.epa.gov/node/272088"),
    "epa_septic_guide": ("EPA: a homeowner's guide to septic systems", "https://www3.epa.gov/npdes/pubs/homeowner_guide_long_customize.pdf"),
    "wa_septic": ("Washington Ecology: funding your septic fix", "https://ecology.wa.gov/blog/september-2025/septicsmart-week-funding-your-septic-fix"),
    "mi_septic": ("Michigan EGLE: Septic Replacement Loan Program", "https://www.michigan.gov/egle/newsroom/mi-environment/2025/07/29/septic"),
    "ma_septic": ("Massachusetts: Community Septic Management Loan Program", "https://www.mass.gov/info-details/community-septic-management-loan-program"),
    "or_septic": ("Oregon DEQ: onsite loans", "https://oregon.gov/deq/Residential/Pages/Onsite-Loans.aspx"),
    "umd_septic": ("University of Maryland Extension: financial resources for septics", "https://extension.umd.edu/resource/financial-resources-septics"),
    "psu_septic": ("Penn State Extension: funding for well and septic repairs", "https://extension.psu.edu/funding-for-private-well-and-septic-system-repairs"),
    "ri_septic": ("Rhode Island DEM: SepticSmart homeowners", "https://dem.ri.gov/programs/water/owts/homeowners.php"),
    "angi_paint_ext": ("Angi: cost to paint a house exterior", "https://www.angi.com/articles/how-much-does-it-cost-paint-house.htm"),
    "angi_paint_int": ("Angi: cost to paint the interior of a house", "https://www.angi.com/articles/7-tips-refresh-interior-walls.htm"),
    "angi_paint_trim": ("Angi: cost to paint trim", "https://www.angi.com/articles/paint-trim-cost.htm"),
    "angi_painters": ("Angi: how much painters charge", "https://www.angi.com/articles/how-much-do-painters-charge.htm"),
    "nw_paint": ("NerdWallet: cost to paint a house", "https://www.nerdwallet.com/home-ownership/home-improvement/learn/save-on-cost-to-paint-a-house"),
    "tioh_paint": ("This Old House: exterior painting cost", "https://www.thisoldhouse.com/painting/exterior-painting-cost"),
    "epa_rrp": ("EPA: Lead Renovation, Repair and Painting Program", "https://www.epa.gov/lead/renovation-repair-and-painting-program"),
    "epa_rrp_consumer": ("EPA: RRP Program for consumers, find a contractor", "https://www.epa.gov/lead/findacontractor"),
    "epa_rrp_faq": ("EPA: RRP Rule frequently asked questions", "https://www.epa.gov/lead/frequent-questions-general-information-about-rrp-rule"),
    "angi_adu": ("Angi: how much do ADUs cost", "https://angi.com/articles/how-much-do-adu-costs.htm"),
    "angi_adu_types": ("Angi: types of ADUs", "https://www.angi.com/articles/adu-types.htm"),
    "homeguide_adu": ("HomeGuide: cost to build an ADU", "https://homeguide.com/costs/adu-cost"),
    "homes_adu": ("Homes.com: what is an ADU", "https://www.homes.com/learn/what-is-an-adu/"),
    "latestcost_adu": ("LatestCost: cost to add an ADU", "https://latestcost.com/how-much-does-it-cost-add-adu/"),
    "fannie_adu": ("Fannie Mae: Accessory Dwelling Units", "https://singlefamily.fanniemae.com/originating-underwriting/mortgage-products/accessory-dwelling-units"),
    "fannie_homestyle_faq": ("Fannie Mae: HomeStyle Renovation FAQs", "https://singlefamily.fanniemae.com/learning-center/originating-and-underwriting/faqs-homestyle-renovation"),
    "fannie_homestyle_guide": ("Fannie Mae Selling Guide: HomeStyle Renovation mortgages", "https://selling-guide.fanniemae.com/sel/b5-3.2-01/homestyle-renovation-mortgages"),
    "fannie_sel_2025": ("Fannie Mae: Selling Guide announcement SEL-2025-10", "https://singlefamily.fanniemae.com/media/document/pdf/announcement-sel-2025-10-selling-guide-updates"),
    "freddie_adu": ("Freddie Mac: ADU FAQ", "https://sf.freddiemac.com/faqs/accessory-dwelling-unit-faq"),
    "mr_adu": ("The Mortgage Reports: home equity loan for ADU or addition", "https://themortgagereports.com/135027/home-equity-loan-for-adu-or-addition"),
    "casita_adu": ("Casita Coalition: ADU Finance Guide for Homeowners (California HCD)", "https://www.hcd.ca.gov/policy-research/accessorydwellingunits/docs/cc%20adu%20finance%20guide%20for%20homeowners%20v5%203.18.21_ada.pdf"),
    "lower_adu": ("Lower: ADU financing options explained", "https://www.lower.com/mortgages/adu-financing-options-explained"),
    "bhg_adu": ("BHG Financial: how to finance an ADU", "https://bhgfinancial.com/personal-loans/home-improvement/how-to-finance-an-adu"),
    "chicago_adu": ("Chicago Cityscape: ADU funding and financing", "https://publish.obsidian.md/chicagocityscape/adufunding"),
    "tioh_mold": ("This Old House: mold remediation cost", "https://www.thisoldhouse.com/foundations/mold-remediation-cost"),
    "angi_mold": ("Angi: how much does mold remediation cost", "https://angi.com/articles/how-much-does-mold-remediation-service-cost.htm"),
    "homeguide_mold": ("HomeGuide: mold remediation cost", "https://www.homeguide.com/costs/mold-removal-cost"),
    "epa_mold_cleanup": ("EPA: Mold cleanup in your home", "https://www.epa.gov/mold/mold-cleanup-your-home"),
    "epa_mold_guide": ("EPA: A brief guide to mold, moisture and your home", "https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home"),
    "tdi_mold": ("Texas Department of Insurance: mold coverage", "https://www.tdi.texas.gov/tips/mold-coverage.html"),
    "md_storm": ("Maryland Insurance Administration: storm related damage FAQs", "https://insurance.maryland.gov/Consumer/Documents/publicnew/Storm-Related-Damage-FAQs.pdf"),
    "nw_mold_ins": ("NerdWallet: does homeowners insurance cover mold", "https://www.nerdwallet.com/insurance/homeowners/learn/does-homeowners-insurance-cover-mold"),
    "insurance_com_mold": ("Insurance.com: when does homeowners insurance cover mold", "https://www.insurance.com/home-and-renters-insurance/coverage/mold-damage.aspx"),
    "experian_mold": ("Experian: does homeowners insurance cover mold", "https://experian.com/blogs/ask-experian/does-homeowners-insurance-cover-mold"),
    "angi_stair": ("Angi: stair lift cost", "https://www.angi.com/articles/how-much-stair-lift-cost.htm"),
    "angi_curved": ("Angi: curved stair lift cost", "https://www.angi.com/articles/curved-stair-chair-lift-cost.htm"),
    "modernize_stair": ("Modernize: stairlift cost guide", "https://modernize.com/stair-lifts/cost-guide"),
    "homeguide_stair": ("HomeGuide: stair lift cost", "https://homeguide.com/costs/stair-lift-cost"),
    "ncoa_stair": ("NCOA: Medicare and stair lifts", "https://www.ncoa.org/article/medicare-and-stair-lifts/"),
    "ca_stair_ins": ("ConsumerAffairs: does insurance cover stair lifts", "https://www.consumeraffairs.com/homeowners/does-insurance-cover-stair-lifts.html"),
    "aarp_home_safety": ("AARP: Medicare and home safety equipment", "https://www.aarp.org/health/medicare-qa-tool/does-medicare-cover-home-safety-equipment.html"),
    "va_hisa": ("VA Prosthetics: HISA grant", "https://www.prosthetics.va.gov/psas/HISA2.asp"),
    "irs_p502": ("IRS Publication 502: medical and dental expenses", "https://www.irs.gov/publications/p502"),
    "aarp_med_tax": ("AARP: medical tax deductions", "https://www.aarp.org/money/taxes/info-2024/medical-tax-deductions.html"),
    "latestcost_stair": ("LatestCost: stair lift cost comparison", "https://latestcost.com/stair-lift-cost-comparison-straight-curved-used-models/"),
    "angi_pergola": ("Angi: pergola cost", "https://www.angi.com/articles/how-much-does-it-cost-build-pergola.htm"),
    "angi_motor_pergola": ("Angi: motorized pergola cost", "https://www.angi.com/articles/motorized-pergola-cost.htm"),
    "lawnlove_pergola": ("Lawn Love: pergola cost", "https://lawnlove.com/blog/pergola-cost/"),
    "fixr_pergola": ("Fixr: cost to build a pergola", "https://www.fixr.com/costs/build-pergola"),
    "bobvila_pergola": ("Bob Vila: what is a pergola", "https://www.bobvila.com/articles/what-is-a-pergola.md"),
    "homelight_pergola": ("HomeLight: front porch pergola and curb appeal", "https://www.homelight.com/blog/front-porch-pergola-curb-appeal/"),
    "signal_pergola": ("Santa Clarita Valley Signal: building a pergola", "https://signalscv.com/2026/08/building-a-pergola-what-to-know-before-you-start/"),
    "flex_pergola": ("Flex Patio: permit or HOA approval for a motorized pergola", "https://flexpatio.com/blogs/news/do-you-need-a-permit-or-hoa-approval-for-a-motorized-pergola"),
    "angi_ev": ("Angi: EV charger installation cost", "https://www.angi.com/articles/homeowners-guide-electric-vehicles.htm"),
    "angi_ev_diy": ("Angi: installing an electric car charging station", "https://angi.com/articles/installing-electric-car-charging-station.htm"),
    "qmerit_ev": ("Qmerit: Level 2 EV charger installation costs", "https://qmerit.com/blog/understanding-your-ev-home-charging-station-costs-for-installation/"),
    "energysage_ev": ("EnergySage: EV charger installation cost", "https://energysage.com/ev-charging/how-much-does-ev-charger-installation-cost/"),
    "solarcom_ev": ("Solar.com: home EV charger installation cost", "https://www.solar.com/learn/ev-charger-installation-cost/"),
    "sunrun_ev": ("Sunrun: how much to install an EV charger", "https://www.sunrun.com/go-solar-center/solar-articles/how-much-to-install-ev-charger-at-home"),
    "irs_30c": ("IRS: alternative fuel vehicle refueling property credit", "https://www.irs.gov/credits-deductions/alternative-fuel-vehicle-refueling-property-credit"),
    "afdc_30c": ("DOE AFDC: alternative fuel infrastructure tax credit", "https://afdc.energy.gov/laws/10513"),
    "angi_termite_tent": ("Angi: termite tenting cost", "https://www.angi.com/articles/termite-tenting-cost.htm"),
    "angi_termite_repair": ("Angi: termite damage repair cost", "https://www.angi.com/articles/termite-damage-repair-cost.htm"),
    "tioh_termite": ("This Old House: termite treatment cost", "https://www.thisoldhouse.com/pest-control/reviews/termite-treatment-cost"),
    "homeadvisor_termite": ("HomeAdvisor: termite treatment cost", "https://homeadvisor.com/cost/environmental-safety/hire-a-termite-control-service"),
    "nerdwallet_termite": ("NerdWallet: does home insurance cover termite damage", "https://www.nerdwallet.com/insurance/homeowners/learn/does-homeowners-insurance-cover-termite-damage"),
    "insurance_com_termite": ("Insurance.com: does homeowners insurance cover termite damage", "https://www.insurance.com/home-and-renters-insurance/coverage/does-homeowners-insurance-cover-termite-damage"),
    "geico_termite": ("GEICO: does homeowners insurance cover termite damage", "https://www.geico.com/information/aboutinsurance/homeowners/does-homeowners-insurance-cover-termite-damage/"),
    "angi_insul": ("Angi: insulation installation cost", "https://www.angi.com/articles/how-much-does-insulation-cost.htm"),
    "fixr_insul": ("Fixr: cost to insulate a home", "https://www.fixr.com/costs/room-insulation"),
    "es_seal": ("ENERGY STAR: why seal and insulate", "https://www.energystar.gov/saveathome/seal_insulate/why-seal-and-insulate"),
    "es_seal_method": ("ENERGY STAR: estimated savings methodology", "https://www.energystar.gov/saveathome/seal_insulate/methodology"),
    "irs_25c": ("IRS: energy credit FAQs (section 25C ended)", "https://www.irs.gov/energycreditfaqs"),
    "ha_hottub": ("HomeAdvisor: cost to install a hot tub", "https://homeadvisor.com/cost/additions-and-remodels/install-a-hot-tub"),
    "angi_pool": ("Angi: cost to build a pool", "https://angi.com/articles/cost-to-build-a-pool.htm"),
    "angi_kitchen": ("Angi: kitchen remodel cost", "https://angi.com/articles/kitchen-ditches-dated-style-remodel.htm"),
    "angi_siding": ("Angi: siding replacement cost", "https://www.angi.com/articles/how-much-does-siding-cost-replace.htm"),
    "angi_garage": ("Angi: garage door replacement cost", "https://angi.com/articles/garage-door-replacement-cost.htm"),
    "angi_deck": ("Angi: cost to build a deck", "https://angi.com/articles/how-much-does-it-cost-build-deck.htm"),
    "angi_floor": ("Angi: flooring installation cost guide", "https://angi.com/articles/how-much-should-my-new-floor-cost.htm"),
    "angi_fence": ("Angi: fence installation cost guide", "https://angi.com/articles/how-much-does-fence-installation-cost.htm"),
    "homeguide_reface": ("HomeGuide: cabinet refacing cost", "https://www.homeguide.com/costs/cabinet-refacing-cost"),
    "achr": ("ACHR News: homeowners planning to finance projects", "https://achrnews.com/articles/144272-more-than-25-of-surveyed-homeowners-plan-to-finance-home-improvement-projects-by-borrowing-from-contractor"),
}

def a(key, text=None):
    label, url = S[key]
    return f'<a href="{url}" rel="noopener" target="_blank">{text or label}</a>'

HOMEOWNER = ["ftc_contractor", "acr"]
GOV = ["hud_title1", "hud_203k", "usda_504"]

# path (exact) or prefix ending in "*" -> source keys. First match wins; exact paths beat prefixes.
PAGE_SOURCES = {
    "/": ["hud_title1", "ftc_contractor", "sba_loans", "claims"],
    "/roof-financing/": ["claims", "hud_title1", "usda_504", "ftc_contractor", "noaa_spc"],
    "/roof-financing/bad-credit-roof-financing/": ["acr", "hud_title1", "usda_504", "ftc_contractor"],
    "/roof-financing/roof-repair-financing/": ["hud_title1", "usda_504", "ftc_contractor"],
    "/roof-financing/commercial-roof-financing/": ["sba_loans", "irs_946"],
    "/hvac-financing/": ["doe_wap", "hud_title1", "cfpb_pace_report", "trane_fin", "carrier_fin", "ftc_contractor"],
    "/hvac-financing/bad-credit-hvac-financing/": ["acr", "doe_wap", "hud_title1", "ftc_contractor"],
    "/solar-financing/": ["cfpb_pace_rule", "cfpb_pace_report", "ftc_contractor"],
    "/home-improvement-financing/": GOV + ["doe_wap", "cfpb_pace_report", "ftc_contractor"],
    "/for-contractors/*": ["achr", "ftc_contractor"],
    "/contractor-business-loans/dump-truck-financing/": ["sba_loans", "irs_946", "irs_2290"],
    "/contractor-business-loans/*": ["sba_loans", "irs_946"],
    "/locations/*": ["claims", "noaa_spc", "hud_title1", "ftc_contractor"],
    "/tools/equipment-loan-calculator/": ["irs_946", "sba_loans"],
    "/tools/factoring-calculator/": ["sba_loans"],
    "/tools/markup-calculator/": ["sba_loans", "irs_946"],
    "/tools/equipment-lease-vs-buy-calculator/": ["irs_946", "sba_loans"],
    "/tools/roof-replacement-cost-calculator/": ["claims", "hud_title1", "ftc_contractor"],
    "/tools/generator-sizing-calculator/": ["doe_wap", "ftc_contractor"],
    "/tools/solar-loan-calculator/": ["cfpb_pace_rule", "cfpb_pace_report", "ftc_contractor"],
    "/tools/hvac-financing-calculator/": ["doe_wap", "trane_fin", "carrier_fin", "acr"],
    "/blog/heat-pump-tax-credit-2026/": ["irs_obbb", "doe_wap", "acr"],
    "/blog/ice-dams-removal-cost-insurance-prevention/": ["irs_obbb", "doe_wap", "ftc_contractor"],
    "/blog/kitchen-remodeling-companies-that-offer-financing/": ["angi_kitchen", "ftc_contractor"],
    "/blog/pool-companies-that-offer-financing/": ["angi_pool", "ftc_contractor"],
    "/blog/basement-waterproofing-financing/": ["angi_basement", "fema_basement", "wa_oic_flood", "mass_flood", "ftc_contractor"],
    "/blog/tree-removal-financing/": ["angi_tree", "thumbtack_tree", "lawnlove_tree", "md_tree", "ia_tree", "geico_tree", "uga_tree", "vt_arborist", "ftc_contractor"],
    "/blog/home-addition-financing/": ["angi_add", "angi_add_room", "bankrate_add", "fixr_add", "angi_add_permit", "evans_add", "sf_assessor", "ris_add_tax", "chase_reno", "ftc_contractor"],
    "/blog/concrete-driveway-financing/": ["angi_drive", "thumbtack_drive", "homeguide_drive", "nerdwallet_drive", "angi_drive_thick", "pca_drive", "cn_drive", "nola_drive", "bloomington_drive", "ofallon_drive", "gr_drive", "bv_apron", "atb_joints", "ftc_contractor"],
    "/blog/septic-system-financing/": ["angi_septic", "angi_septic_field", "angi_septic_repair", "angi_septic_permit", "angi_cesspool", "bv_septic", "wtop_septic", "epa_septic_fund", "epa_septic_care", "epa_septic_faq", "epa_septic_guide", "wa_septic", "mi_septic", "ma_septic", "or_septic", "umd_septic", "psu_septic", "ri_septic", "ftc_contractor"],
    "/blog/painting-companies-that-offer-financing/": ["angi_paint_ext", "angi_paint_int", "angi_paint_trim", "angi_painters", "nw_paint", "tioh_paint", "epa_rrp", "epa_rrp_consumer", "epa_rrp_faq", "ftc_contractor"],
    "/blog/adu-financing/": ["angi_adu", "angi_adu_types", "homeguide_adu", "homes_adu", "latestcost_adu", "fannie_adu", "fannie_homestyle_faq", "fannie_homestyle_guide", "fannie_sel_2025", "freddie_adu", "mr_adu", "casita_adu", "lower_adu", "bhg_adu", "chicago_adu", "ftc_contractor"],
    "/blog/mold-remediation-financing/": ["tioh_mold", "angi_mold", "homeguide_mold", "epa_mold_cleanup", "epa_mold_guide", "tdi_mold", "md_storm", "nw_mold_ins", "insurance_com_mold", "experian_mold", "ftc_contractor"],
    "/blog/stair-lift-financing/": ["angi_stair", "angi_curved", "modernize_stair", "homeguide_stair", "ncoa_stair", "ca_stair_ins", "aarp_home_safety", "va_hisa", "irs_p502", "aarp_med_tax", "latestcost_stair"],
    "/blog/pergola-financing/": ["angi_pergola", "angi_motor_pergola", "lawnlove_pergola", "fixr_pergola", "bobvila_pergola", "homelight_pergola", "signal_pergola", "flex_pergola", "ftc_contractor"],
    "/blog/ev-charger-financing/": ["angi_ev", "angi_ev_diy", "qmerit_ev", "energysage_ev", "solarcom_ev", "sunrun_ev", "irs_30c", "afdc_30c", "ftc_contractor"],
    "/blog/termite-treatment-financing/": ["angi_termite_tent", "angi_termite_repair", "tioh_termite", "homeadvisor_termite", "nerdwallet_termite", "insurance_com_termite", "geico_termite", "ftc_contractor"],
    "/blog/insulation-financing/": ["angi_insul", "fixr_insul", "es_seal", "es_seal_method", "irs_25c", "ftc_contractor"],
    "/blog/hot-tub-financing-how-it-works/": ["ha_hottub", "angi_hottub_wiring", "angi_hottub_run", "angi_swimspa", "angi_inground_tub", "ftc_contractor"],
    "/blog/landscaping-companies-that-offer-financing/": ["ha_landscape", "angi_hardscape", "angi_retaining", "ftc_contractor"],
    "/blog/siding-companies-that-offer-financing/": ["angi_siding", "ftc_contractor"],
    "/blog/garage-door-companies-that-offer-financing/": ["angi_garage", "ftc_contractor"],
    "/blog/deck-companies-that-offer-financing/": ["angi_deck", "ftc_contractor"],
    "/blog/flooring-companies-that-offer-financing/": ["angi_floor", "ftc_contractor"],
    "/blog/fence-companies-that-offer-financing/": ["angi_fence", "ftc_contractor"],
    "/blog/cabinet-refacing-cost-vs-replacing/": ["angi_reface", "homeguide_reface", "ftc_contractor"],
    "/tools/pool-loan-calculator/": ["ftc_contractor", "acr"],
    "/tools/fence-cost-calculator/": ["ftc_contractor", "acr"],
    "/tools/*": ["hud_title1", "acr"],
    "/blog/roof-financing-after-hail-damage/": ["claims", "noaa_spc", "ftc_contractor", "hud_title1"],
    "/blog/does-insurance-cover-roof-replacement/": ["claims", "noaa_spc", "ftc_contractor"],
    "/blog/how-much-does-a-new-roof-cost-per-month/": ["hud_title1", "usda_504", "acr"],
    "/blog/how-to-finance-a-new-roof/": GOV + ["ftc_contractor"],
    "/blog/heloc-vs-roof-loan/": ["hud_title1", "hud_203k", "ftc_contractor"],
    "/blog/roofing-companies-that-offer-financing/": ["ftc_contractor", "hud_title1"],
    "/blog/how-to-get-hvac-financing-with-bad-credit/": ["acr", "doe_wap", "hud_title1"],
    "/blog/furnace-and-ac-replacement-financing/": ["doe_wap", "cfpb_pace_report", "ftc_contractor"],
    "/blog/how-construction-invoice-factoring-works/": ["sba_loans"],
    "/blog/used-vs-new-dump-truck-financing/": ["irs_2290", "irs_946", "sba_loans"],
    "/blog/equipment-financing-vs-leasing/": ["irs_946", "sba_loans"],
    "/blog/why-contractors-lose-jobs-without-financing/": ["achr", "ftc_contractor"],
    "/blog/how-to-offer-financing-to-customers/": ["achr", "cfpb_pace_rule"],
    "/blog/best-contractor-financing-companies/": ["achr", "sba_loans"],
    "/blog/how-to-bid-construction-jobs/": ["sba_loans", "irs_946"],
    "/blog/*": ["ftc_contractor", "acr"],
    "/about/": ["ftc_contractor"],
    "/how-we-make-money/": ["ftc_contractor"],
    "*": HOMEOWNER,  # every other consumer page (plumbing, siding, pool, etc.)
}
NO_SOURCES = {"/privacy/", "/terms/", "/accessibility/", "/do-not-sell/", "/blog/", "/locations/", "/tools/"}

def sources_for(path):
    if path in NO_SOURCES:
        return []
    if path in PAGE_SOURCES:
        return PAGE_SOURCES[path]
    best = None
    for k in PAGE_SOURCES:
        if k.endswith("*") and k != "*" and path.startswith(k[:-1]):
            if best is None or len(k) > len(best):
                best = k
    return PAGE_SOURCES[best] if best else PAGE_SOURCES["*"]

def sources_block(path):
    keys = sources_for(path)
    if not keys:
        return ""
    items = "".join(f"<li>{a(k)}</li>" for k in keys)
    try:
        from local_rules import SOURCE_LINKS
        from cities import CITIES
        for c in CITIES:
            if c[3] == path and c[0] in SOURCE_LINKS:
                items += "".join(f"<li><a href='{u}' rel='nofollow noopener'>{t}</a></li>" for t, u in SOURCE_LINKS[c[0]])
    except ImportError:
        pass
    return ("<section class='sources' aria-labelledby='sources-h'><h2 id='sources-h'>Sources and further reading</h2>"
            "<p>Primary sources we rely on for this page. Program rules change, so check the source before you rely on a figure.</p>"
            f"<ul>{items}</ul></section>")

SOURCES_CSS = """
.sources{margin-top:40px;padding:22px 24px;border:1px solid var(--line);border-radius:10px;background:var(--surface)}
.sources h2{font-size:1.15rem;margin:0 0 6px}
.sources p{color:var(--muted);font-size:.92rem;margin:0 0 10px}
.sources ul{margin:0;padding-left:1.1em;display:grid;gap:6px;font-size:.95rem}
"""


# ---------------------------------------------------------------- competitor-gap content
GOV_OPTION = ("Government-backed home repair loans",
    f"{a('hud_title1', 'FHA Title I')} loans are made by HUD-approved lenders for improvements that protect or improve a home's livability: up to $25,000 on a single-family home, terms up to 20 years, and loans over $7,500 must be secured by the property. In eligible rural areas, {a('usda_504', 'USDA Section 504')} offers repair loans to very-low-income owners and grants of up to $10,000 to owners 62 and older.",
    "Pros: insured or subsidized programs; may suit thinner equity or lower credit.",
    "Cons: fewer participating lenders, more paperwork and slower closing than a personal loan.")

CASHOUT_OPTION = ("Cash-out refinance",
    f"Replace your mortgage with a larger one and take the difference in cash. FHA's {a('hud_203k', '203(k)')} program goes further and rolls the cost of repairs into a purchase or refinance mortgage.",
    "Pros: often the lowest rate per dollar for very large projects.",
    "Cons: closing costs, a new long mortgage term, and it rarely makes sense if your current rate is lower than today's.")

WAP_OPTION = ("Weatherization and utility programs",
    f"The Department of Energy's {a('doe_wap', 'Weatherization Assistance Program')} pays for energy upgrades, sometimes including furnace repair or replacement, for eligible lower-income homeowners and renters. You apply through your state's weatherization agency. Many utilities add rebates or on-bill financing.",
    "Pros: grant-funded work for those who qualify; rebates reduce what you borrow.",
    "Cons: income limits, waiting lists and not for emergencies.")

VET_SECTION = ("Check the contractor before you check the financing", f"""<p>Financing problems often start as contractor problems. The Federal Trade Commission's guide to {a('ftc_contractor', 'hiring a contractor')} lists the warning signs worth knowing: door-to-door solicitation after a storm, pressure to pay the whole job up front, cash-only terms, and a contractor who steers you to a lender they know before you've seen a written quote.</p>
<ul><li>Get written quotes from more than one licensed, insured company, on the same scope.</li>
<li>Confirm permits are included and who pulls them.</li>
<li>Read the financing documents separately from the work contract. They are two agreements, and the loan is with the lender, not the contractor.</li>
<li>Never sign a blank or partly blank loan application.</li></ul>""")

PACE_SECTION = ("PACE financing: read this before you sign", f"""<p>Some contractors offer Property Assessed Clean Energy (PACE) financing for HVAC, solar and other energy upgrades. Instead of a loan payment, you repay through a special assessment on your property tax bill, secured by a lien on the home. The Consumer Financial Protection Bureau studied these loans and found they {a('cfpb_pace_report', 'raised property taxes by about $2,700 a year on average and increased mortgage delinquency')}. In December 2024 the CFPB {a('cfpb_pace_rule', 'finalized rules')} that require PACE lenders to check your ability to repay.</p>
<p>PACE can still be the right tool for some homeowners, but ask how the assessment changes your tax bill and escrow payment, whether your mortgage lender allows it, and what happens if you sell. Compare it with an unsecured loan before you sign.</p>""")

GOV_SECTION = ("Government-backed options most homeowners don't hear about", f"""<p>Three federal programs are worth a look before a high-APR loan, especially with lower credit or limited equity:</p>
<ul><li><strong>{a('hud_title1', 'FHA Title I property improvement loans')}.</strong> Made by HUD-approved lenders, up to $25,000 for a single-family home with terms up to 20 years. Loans over $7,500 must be secured by the home, and the home must have been occupied for at least 90 days.</li>
<li><strong>{a('hud_203k', 'FHA 203(k) rehabilitation mortgages')}.</strong> Combine the cost of repairs with a home purchase or refinance in one FHA-insured mortgage. Best for large projects.</li>
<li><strong>{a('usda_504', 'USDA Section 504 home repair')}.</strong> For very-low-income owners in eligible rural areas: low-rate repair loans repaid over 20 years, and grants of up to $10,000 for owners 62 and older to remove health and safety hazards.</li></ul>
<p>None of these is fast, and not every lender participates. They suit planned projects better than an emergency.</p>""")


MFR_HVAC_OPTION = ("Manufacturer financing programs",
    f"Major brands run financing programs through their dealers, usually with a bank partner such as Synchrony or Wells Fargo. {a('trane_fin', 'Trane')} and {a('carrier_fin', 'Carrier')} publish theirs; Lennox, Rheem and others have similar programs. Promotional rates are often tied to specific higher-efficiency equipment.",
    "Pros: promotional APRs on new equipment; applied for at the dealer visit.",
    "Cons: only through participating dealers and only on that brand's equipment; promotional terms may be deferred interest.")

MFR_ROOF_OPTION = ("Manufacturer and direct-lender programs",
    "Shingle makers such as GAF and Owens Corning offer financing through their certified contractor networks, and some banks (LightStream, for example) make unsecured roofing loans directly. Both are worth comparing against a marketplace offer on APR, fees and term.",
    "Pros: brand-backed programs often come with upgraded warranties; direct lenders can fund within days.",
    "Cons: tied to a certified contractor or a single lender's credit criteria, so there's no comparison built in.")

PLATFORM_SECTION = ("How to compare contractor financing platforms", f"""<p>Searching for contractor financing turns up platforms such as Hearth, Acorn Finance and HFS Financial, bank programs such as Regions, and manufacturer-backed plans. They differ on things that matter to your margins. Compare them on:</p>
<ul><li><strong>Dealer fees by plan.</strong> The fee on a promotional 0% plan can be several points of the job; standard-rate plans are often free to the contractor.</li>
<li><strong>Credit coverage.</strong> One prime lender, or a waterfall with second-look lenders for declined customers?</li>
<li><strong>Funding timing.</strong> On completion only, or with a draw at the start of larger jobs?</li>
<li><strong>Closed-loop or open.</strong> Some programs restrict funds to your company; marketplaces let the homeowner take the loan anywhere.</li>
<li><strong>Tools your reps will actually use.</strong> A mobile pre-qualification link with a soft pull beats a PDF application.</li>
<li><strong>Trade fit.</strong> A program built for roofing or HVAC approves more of the right customers than a generic one.</li></ul>
<p>We've written up the main providers in <a href="/blog/best-contractor-financing-companies/">best contractor financing companies</a> and the sales side in <a href="/blog/why-contractors-lose-jobs-without-financing/">why contractors lose jobs without financing</a>.</p>""")


def apply(pages_by_path):
    """Mutate page dicts in place. pages_by_path: {path: dict} across all generated page types."""
    def P(path):
        return pages_by_path.get(path)

    roof = P("/roof-financing/")
    if roof:
        roof["options"] = list(roof["options"]) + [MFR_ROOF_OPTION, GOV_OPTION, CASHOUT_OPTION]
        roof["sections"] = list(roof["sections"]) + [GOV_SECTION, VET_SECTION]
    hvac = P("/hvac-financing/")
    if hvac:
        hvac["options"] = list(hvac["options"]) + [MFR_HVAC_OPTION, WAP_OPTION, GOV_OPTION]
        hvac["sections"] = list(hvac["sections"]) + [PACE_SECTION, VET_SECTION]
    for path in ("/roof-financing/bad-credit-roof-financing/", "/hvac-financing/bad-credit-hvac-financing/"):
        pg = P(path)
        if pg:
            extra = WAP_OPTION if "hvac" in path else GOV_OPTION
            if pg.get("options"):
                pg["options"] = list(pg["options"]) + [extra]
            pg["sections"] = list(pg.get("sections", [])) + [("Check your reports first", f"<p>Before you apply, pull your free reports from all three bureaus at {a('acr', 'AnnualCreditReport.com')}, the official site, and dispute anything that's wrong. Paying a card balance below about 30% of its limit before the next statement can also help.</p>")]
    rr = P("/roof-financing/roof-repair-financing/")
    if rr:
        rr["sections"] = list(rr["sections"]) + [("Low-cost programs for essential repairs", f"<p>If the repair is about safety or keeping the house livable, check two federal programs first: {a('hud_title1', 'FHA Title I')} property improvement loans through HUD-approved lenders, and in rural areas {a('usda_504', 'USDA Section 504')} repair loans and grants. Both move slower than a personal loan, so they suit planned repairs more than an active leak.</p>")]
    solar = P("/solar-financing/")
    if solar and solar.get("sections") is not None:
        solar["sections"] = list(solar["sections"]) + [PACE_SECTION]
    hub = P("/home-improvement-financing/")
    if hub:
        hub["prose"] = hub.get("prose", "") + f"<h2 id='{'government-backed'}'>{GOV_SECTION[0]}</h2>{GOV_SECTION[1]}<h2 id='pace'>{PACE_SECTION[0]}</h2>{PACE_SECTION[1]}<h2 id='vet-contractor'>{VET_SECTION[0]}</h2>{VET_SECTION[1]}"
    fc = P("/for-contractors/")
    if fc:
        fc["sections"] = list(fc.get("sections", [])) + [PLATFORM_SECTION]
    cbl = P("/contractor-business-loans/")
    if cbl:
        cbl["prose"] = cbl.get("prose", "") + f"""<h2 id='sba'>SBA-backed loans for contractors</h2><p>The {a('sba_loans', 'U.S. Small Business Administration')} guarantees part of loans made by participating lenders, including the 7(a) program for working capital and equipment and microloans for smaller amounts. SBA loans usually carry longer terms than online lenders but take longer to close and need more documentation. They're worth comparing for larger, planned purchases rather than next-week payroll.</p>
<p>For equipment, ask your accountant how Section 179 and bonus depreciation apply this year; {a('irs_946', 'IRS Publication 946')} sets out the rules.</p>"""

    # ---- internal links for weakly linked pages
    def add_related(path, *links):
        pg = P(path)
        if not pg:
            return
        rel = list(pg.get("related", []))
        for lk in links:
            if lk[1] != path and lk[1] not in [r[1] for r in rel]:
                rel.append(lk)
        pg["related"] = rel

    tools_hub = ("All financing calculators", "/tools/")
    add_related("/tools/roof-financing-calculator/", tools_hub, ("Equipment loan calculator", "/tools/equipment-loan-calculator/"))
    add_related("/tools/equipment-loan-calculator/", tools_hub, ("Roof financing calculator", "/tools/roof-financing-calculator/"))
    add_related("/roof-financing/", ("Commercial roof financing", "/roof-financing/commercial-roof-financing/"), ("Roof replacement cost calculator", "/tools/roof-replacement-cost-calculator/"))
    add_related("/hvac-financing/", ("HVAC financing calculator", "/tools/hvac-financing-calculator/"))
    add_related("/remodel-financing/kitchen/", ('Cabinet refacing cost: per door, per kitchen and vs replacing', '/blog/cabinet-refacing-cost-vs-replacing/'))
    add_related("/remodel-financing/bathroom/", ('Cabinet refacing cost: per door, per kitchen and vs replacing', '/blog/cabinet-refacing-cost-vs-replacing/'))
    add_related("/blog/how-much-does-a-kitchen-remodel-cost/", ('Cabinet refacing cost: per door, per kitchen and vs replacing', '/blog/cabinet-refacing-cost-vs-replacing/'))
    add_related("/blog/how-much-does-a-bathroom-remodel-cost/", ('Cabinet refacing cost: per door, per kitchen and vs replacing', '/blog/cabinet-refacing-cost-vs-replacing/'))
    add_related("/remodel-financing/", ('Cabinet refacing cost: per door, per kitchen and vs replacing', '/blog/cabinet-refacing-cost-vs-replacing/'))
    add_related("/roof-financing/roof-repair-financing/", ("Ice dams: removal cost, insurance and prevention", "/blog/ice-dams-removal-cost-insurance-prevention/"))
    add_related("/blog/what-to-do-if-pipes-freeze/", ("Ice dams: removal cost, insurance and prevention", "/blog/ice-dams-removal-cost-insurance-prevention/"))
    add_related("/blog/heat-pump-tax-credit-2026/", ("Ice dams: removal cost, insurance and prevention", "/blog/ice-dams-removal-cost-insurance-prevention/"))
    add_related("/hvac-financing/bad-credit-hvac-financing/", ("HVAC financing calculator", "/tools/hvac-financing-calculator/"))
    add_related("/pool-financing/", ("Pool loan calculator", "/tools/pool-loan-calculator/"))
    add_related("/fence-financing/", ("Fence cost calculator", "/tools/fence-cost-calculator/"))
    FC = ("Fence companies that offer financing", "/blog/fence-companies-that-offer-financing/")
    KC = ("Kitchen remodeling companies that offer financing", "/blog/kitchen-remodeling-companies-that-offer-financing/")
    for _kp in ("/remodel-financing/kitchen/", "/remodel-financing/", "/blog/how-much-does-a-kitchen-remodel-cost/", "/blog/cabinet-refacing-cost-vs-replacing/", "/home-improvement-financing/"):
        add_related(_kp, KC)
    SD = ("Siding companies that offer financing", "/blog/siding-companies-that-offer-financing/")
    for _sp in ("/siding-financing/", "/blog/siding-replacement-cost/", "/window-financing/", "/home-improvement-financing/", "/blog/window-companies-that-offer-financing/"):
        add_related(_sp, SD)
    PL = ("Pool companies that offer financing", "/blog/pool-companies-that-offer-financing/")
    for _pp in ("/pool-financing/", "/tools/pool-loan-calculator/", "/landscaping-financing/", "/home-improvement-financing/", "/blog/deck-companies-that-offer-financing/", "/blog/fence-companies-that-offer-financing/"):
        add_related(_pp, PL)
    LS = ("Landscaping companies that offer financing", "/blog/landscaping-companies-that-offer-financing/")
    for _lp in ("/landscaping-financing/", "/deck-financing/", "/fence-financing/", "/pool-financing/", "/home-improvement-financing/", "/blog/pool-companies-that-offer-financing/", "/blog/deck-companies-that-offer-financing/"):
        add_related(_lp, LS)
    HT = ("Hot tub financing", "/blog/hot-tub-financing-how-it-works/")
    for _hp in ("/pool-financing/", "/landscaping-financing/", "/deck-financing/", "/home-improvement-financing/", "/blog/pool-companies-that-offer-financing/", "/blog/landscaping-companies-that-offer-financing/", "/tools/pool-loan-calculator/"):
        add_related(_hp, HT)
    BW = ("Basement waterproofing financing", "/blog/basement-waterproofing-financing/")
    for _bp in ("/foundation-repair-financing/", "/plumbing-financing/", "/home-improvement-financing/", "/blog/does-insurance-cover-foundation-repair/", "/blog/plumbers-that-offer-financing/", "/blog/what-to-do-if-pipes-freeze/"):
        add_related(_bp, BW)
    IN = ("Insulation financing", "/blog/insulation-financing/")
    for _ip in ("/hvac-financing/", "/home-improvement-financing/", "/window-financing/", "/siding-financing/", "/blog/heat-pump-tax-credit-2026/", "/blog/ice-dams-removal-cost-insurance-prevention/", "/blog/hvac-companies-that-offer-financing/"):
        add_related(_ip, IN)
    TR = ("Tree removal financing", "/blog/tree-removal-financing/")
    for _tp in ("/landscaping-financing/", "/fence-financing/", "/home-improvement-financing/", "/roof-financing/", "/blog/does-insurance-cover-roof-replacement/", "/blog/roof-financing-after-hail-damage/", "/blog/landscaping-companies-that-offer-financing/"):
        add_related(_tp, TR)
    HA = ("Home addition financing", "/blog/home-addition-financing/")
    for _ap in ("/home-improvement-financing/", "/remodel-financing/", "/blog/how-much-does-a-kitchen-remodel-cost/", "/blog/how-much-does-a-bathroom-remodel-cost/", "/blog/heloc-vs-roof-loan/", "/blog/insulation-financing/", "/blog/flooring-companies-that-offer-financing/"):
        add_related(_ap, HA)
    CD = ("Concrete driveway financing", "/blog/concrete-driveway-financing/")
    for _cp in ("/landscaping-financing/", "/deck-financing/", "/fence-financing/", "/garage-door-financing/", "/home-improvement-financing/", "/blog/landscaping-companies-that-offer-financing/", "/blog/deck-companies-that-offer-financing/", "/blog/garage-door-companies-that-offer-financing/"):
        add_related(_cp, CD)
    SS = ("Septic system financing", "/blog/septic-system-financing/")
    for _sp in ("/home-improvement-financing/", "/blog/home-addition-financing/", "/blog/concrete-driveway-financing/", "/blog/heloc-vs-roof-loan/", "/blog/tree-removal-financing/", "/blog/landscaping-companies-that-offer-financing/"):
        add_related(_sp, SS)
    PN = ("Painting companies that offer financing", "/blog/painting-companies-that-offer-financing/")
    for _pp in ("/home-improvement-financing/", "/blog/siding-companies-that-offer-financing/", "/blog/flooring-companies-that-offer-financing/", "/blog/deck-companies-that-offer-financing/", "/blog/fence-companies-that-offer-financing/", "/blog/concrete-driveway-financing/"):
        add_related(_pp, PN)
    AN = ("ADU financing", "/blog/adu-financing/")
    for _pp in ("/home-improvement-financing/", "/blog/home-addition-financing/", "/blog/basement-waterproofing-financing/", "/blog/garage-door-companies-that-offer-financing/", "/blog/concrete-driveway-financing/"):
        add_related(_pp, AN)
    MN = ("Mold remediation financing", "/blog/mold-remediation-financing/")
    for _pp in ("/home-improvement-financing/", "/blog/basement-waterproofing-financing/", "/blog/insulation-financing/", "/blog/does-insurance-cover-foundation-repair/", "/blog/what-to-do-if-pipes-freeze/"):
        add_related(_pp, MN)
    SL = ("Stair lift financing", "/blog/stair-lift-financing/")
    for _sp in ["/home-improvement-financing/", "/blog/adu-financing/", "/blog/home-addition-financing/", "/remodel-financing/bathroom/"]:
        add_related(_sp, SL)
    PG = ("Pergola financing", "/blog/pergola-financing/")
    for _pp in ["/home-improvement-financing/", "/deck-financing/", "/landscaping-financing/", "/blog/concrete-driveway-financing/"]:
        add_related(_pp, PG)
    EV = ("EV charger financing", "/blog/ev-charger-financing/")
    for _ep in ["/home-improvement-financing/", "/solar-financing/", "/generator-financing/", "/blog/whole-house-generator-cost/"]:
        add_related(_ep, EV)
    TM = ("Termite treatment financing", "/blog/termite-treatment-financing/")
    for _tp in ["/home-improvement-financing/", "/foundation-repair-financing/", "/blog/mold-remediation-financing/", "/blog/basement-waterproofing-financing/"]:
        add_related(_tp, TM)
    GD = ("Garage door companies that offer financing", "/blog/garage-door-companies-that-offer-financing/")
    for _gp in ("/garage-door-financing/", "/window-financing/", "/siding-financing/", "/home-improvement-financing/", "/blog/window-companies-that-offer-financing/"):
        add_related(_gp, GD)
    DK = ("Deck companies that offer financing", "/blog/deck-companies-that-offer-financing/")
    for _dp in ("/deck-financing/", "/fence-financing/", "/landscaping-financing/", "/home-improvement-financing/", "/blog/fence-companies-that-offer-financing/", "/blog/how-much-does-a-fence-cost/"):
        add_related(_dp, DK)
    FL = ("Flooring companies that offer financing", "/blog/flooring-companies-that-offer-financing/")
    for _fp in ("/flooring-financing/", "/home-improvement-financing/", "/remodel-financing/", "/blog/how-much-does-a-kitchen-remodel-cost/", "/blog/how-much-does-a-bathroom-remodel-cost/", "/blog/window-companies-that-offer-financing/"):
        add_related(_fp, FL)
    add_related("/fence-financing/", FC)
    add_related("/blog/how-much-does-a-fence-cost/", FC)
    add_related("/tools/fence-cost-calculator/", FC)
    add_related("/fence-and-deck-financing/", FC)
    add_related("/blog/window-companies-that-offer-financing/", FC)
    add_related("/generator-financing/", ("Generator sizing calculator", "/tools/generator-sizing-calculator/"))
    add_related("/solar-financing/", ("Solar loan calculator", "/tools/solar-loan-calculator/"))
    add_related("/contractor-business-loans/invoice-factoring/", ("Factoring calculator", "/tools/factoring-calculator/"))
    add_related("/contractor-business-loans/working-capital/", ("Factoring calculator", "/tools/factoring-calculator/"), ("Markup calculator", "/tools/markup-calculator/"))
    add_related("/contractor-business-loans/equipment-financing/", ("Equipment lease vs buy calculator", "/tools/equipment-lease-vs-buy-calculator/"))
    add_related("/for-contractors/", ("Markup calculator", "/tools/markup-calculator/"))
    add_related("/blog/how-to-bid-construction-jobs/", ("Markup calculator", "/tools/markup-calculator/"))
    add_related("/blog/how-construction-invoice-factoring-works/", ("Factoring calculator", "/tools/factoring-calculator/"))
    add_related("/blog/equipment-financing-vs-leasing/", ("Equipment lease vs buy calculator", "/tools/equipment-lease-vs-buy-calculator/"))
    add_related("/blog/whole-house-generator-cost/", ("Generator sizing calculator", "/tools/generator-sizing-calculator/"))
    add_related("/blog/how-much-does-a-fence-cost/", ("Fence cost calculator", "/tools/fence-cost-calculator/"))
    add_related("/blog/how-much-does-a-new-roof-cost-per-month/", ("Roof replacement cost calculator", "/tools/roof-replacement-cost-calculator/"))
    add_related("/roof-financing/metal-roof-financing/", ("Roof repair financing", "/roof-financing/roof-repair-financing/"), ("Commercial roof financing", "/roof-financing/commercial-roof-financing/"))
    add_related("/roof-financing/bad-credit-roof-financing/", ("Roof repair financing", "/roof-financing/roof-repair-financing/"))
    add_related("/contractor-business-loans/", ("Commercial roof financing", "/roof-financing/commercial-roof-financing/"))
    add_related("/for-contractors/roofing/", ("Commercial roof financing", "/roof-financing/commercial-roof-financing/"))
    for gpath in ("/generator-financing/", "/home-improvement-financing/", "/fence-and-deck-financing/", "/window-financing/"):
        add_related(gpath, ("Garage door financing", "/garage-door-financing/"))
    trade_loans = [("HVAC business loans", "/contractor-business-loans/hvac/"), ("Plumbing business loans", "/contractor-business-loans/plumbing/"), ("Landscaping business loans", "/contractor-business-loans/landscaping/")]
    for p in ("/contractor-business-loans/working-capital/", "/contractor-business-loans/equipment-financing/", "/contractor-business-loans/line-of-credit/", "/for-contractors/hvac/", "/for-contractors/plumbing/", "/for-contractors/landscaping/"):
        add_related(p, *trade_loans)
    for p in ("/for-contractors/hvac/", "/for-contractors/roofing/", "/for-contractors/remodeling/", "/solar-financing/"):
        add_related(p, ("Solar contractor financing", "/for-contractors/solar/"))
    add_related("/about/", ("Locations we serve", "/locations/"), ("Financing guides", "/blog/"), ("Calculators", "/tools/"))
