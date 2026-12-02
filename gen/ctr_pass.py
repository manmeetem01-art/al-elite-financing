"""Dec 2, 2026 CTR pass from GSC (28 days to 29 Nov: 11 clicks, 24.9k impressions, avg pos 47).
Pages already at positions 3-20 for real queries but with ~0 clicks: titles and meta descriptions are rewritten
around the exact queries Google shows them for, and exact-question FAQs are added (no new factual claims)."""

TITLES = {
    "/roof-financing/metal-roof-financing/": "Standing Seam Metal Roof Financing Options & Loans (2026)",
    "/blog/roofing-companies-that-offer-financing/": "Roofing Companies That Offer Financing: How It Works (2026)",
    "/blog/how-to-get-hvac-financing-with-bad-credit/": "HVAC Financing With Bad Credit: A Step-by-Step Plan (2026)",
    "/blog/hvac-companies-that-offer-financing/": "HVAC Companies That Offer Financing: How Plans Work (2026)",
    "/locations/kansas/wichita/": "Roofing Companies That Finance in Wichita, KS | AL Elite",
}
METAS = {
    "/roof-financing/metal-roof-financing/": "Standing seam financing options: unsecured loans, longer terms for a longer-lasting roof, insurance discounts and example payments. Soft-pull check first.",
    "/blog/roofing-companies-that-offer-financing/": "Roofing companies with financing near you: how their plans work, what they really cost and 8 questions to ask before you sign. Compare soft-pull options.",
    "/blog/how-to-get-hvac-financing-with-bad-credit/": "AC died and credit is low? Shrink the amount, check with soft pulls, add a co-applicant and avoid bad offers. A realistic plan with example payments.",
    "/blog/hvac-companies-that-offer-financing/": "Do HVAC companies offer financing? How their plans work, what they cost, manufacturer programs, how to find one near you and 8 questions to ask.",
    "/locations/kansas/wichita/": "Wichita roofers that finance: how roofing company plans work, what to ask, plus home improvement loans for HVAC, remodels, fences and more in Kansas.",
}
FAQS = {
    "/roof-financing/metal-roof-financing/": [
        ("What are the financing options for a standing seam metal roof?", "The main routes are an unsecured home improvement loan, the roofing company's lender partner, and home equity borrowing for larger jobs. Standing seam costs more up front than shingles, so compare terms as well as rates: a longer term lowers the payment but raises total interest. Check options with a soft-pull pre-qualification first."),
        ("Is metal roof financing different from regular roof financing?", "The products are the same loans, but metal roofs usually cost more, so the amount financed is larger and the term matters more. Ask whether the lender allows longer terms and check for origination fees."),
    ],
    "/blog/roofing-companies-that-offer-financing/": [
        ("Are there roofing companies with financing near me?", "Most established roofing companies offer financing through a lender partner. When you call for quotes, ask whether they offer it, through which lender, and whether pre-qualification uses a soft pull. You can also check options independently and pay any roofer like cash."),
        ("Do roofing contractors that finance charge more?", "Some build the lender's fee into the price, especially on 0% promotional plans. Ask for the cash price and the financed price, and compare the total repaid, not just the monthly payment."),
    ],
    "/blog/how-to-get-hvac-financing-with-bad-credit/": [
        ("How can I get HVAC financing with bad credit?", "Shrink the amount (get two or three quotes on a correctly sized system), check your credit reports for errors, shop with soft-pull pre-qualifications, consider a co-applicant and show all income. Avoid 'guaranteed approval' offers that hide high fees."),
        ("Does HVAC financing include labor?", "Usually the loan covers the total installed price on the quote, which includes equipment and labor. Confirm that the quote and the loan amount match, and ask whether permits and haul-away are included."),
    ],
}

def apply(P):
    for path, t in TITLES.items():
        if path in P:
            P[path]["title"] = t
    for path, m in METAS.items():
        if path in P:
            P[path]["meta"] = m
    for path, qs in FAQS.items():
        p = P.get(path)
        if not p:
            print("ctr_pass: missing", path)
            continue
        have = {q for q, _ in p.get("faqs", [])}
        p["faqs"] = list(p.get("faqs", [])) + [x for x in qs if x[0] not in have]
