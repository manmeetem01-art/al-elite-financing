"""Trust / E-E-A-T pages: About, How we make money, Lender network, and legal shells (counsel to complete)."""
from common import *
HOME = ("Home", "/")

ABOUT = dict(
    path="/about/", crumbs=[HOME, ("About", "/about/")], eyebrow="About AL Elite", h1="About AL Elite Financing",
    title="About AL Elite Financing | Who We Are & How We Work", meta="Who AL Elite Financing is, what we do and don't do, who writes and reviews our financing pages, and how to reach us. A matching service for homeowners and contractors, not a lender.",
    answer="AL Elite Financing is a US financing marketplace for home improvement. We match homeowners with consumer lenders for roof, HVAC and other projects, and match contractors with business lenders for capital and with customer-financing programs. We don't lend, set rates or make credit decisions, and we're paid by lenders and partner contractors rather than by the people we match.",
    prose="""<h2>What we do</h2><p>Two things. For homeowners, we take one request and route it to lenders in our network who fund that kind of project in that state, so they can compare offers instead of applying blind. For contractors, we do the same for business capital, and we set them up to offer financing to their customers through the same network.</p>
<h2>What we don't do</h2><ul><li>We don't lend money. Every loan comes from a third-party lender.</li><li>We don't set rates, fees or terms. The lender does.</li><li>We don't make credit decisions or promise approval. Nobody honest can.</li><li>We don't collect Social Security numbers or account numbers. The lender does, securely, at application.</li><li>We don't sell your information.</li></ul>
<h2>Who writes and reviews our pages</h2><p>Lending is "your money or your life" territory, and we treat it that way. Every financing page carries the name of the person who wrote it and the finance professional who reviewed it, with their background.</p>
<div class="verify"><strong>Before launch, add real people here:</strong> name, title, credentials and a short bio for each author and reviewer, with a photo. Google and readers both check. Do not launch finance pages with placeholder bylines.</div>
<h2>Where we operate</h2><p>Nationwide in the United States, with local pages for 20 storm-prone metros. Lender availability varies by state. <span class="placeholder">[State licensing / registration details as advised by counsel.]</span></p>
<!-- TODO: Company details section (legal entity name, state of formation, registered address, phone, email) -->""",
    faqs=[("Is AL Elite Financing a lender?", "No. We're a matching service. Lenders in our network make the offers and the decisions."), ("How does AL Elite make money?", "Lenders and partner contractors pay us for introductions. Homeowners and contractors seeking financing pay nothing. Full detail on our <a href='/how-we-make-money/'>how we make money</a> page.")],
    related=[("How we make money", "/how-we-make-money/"), ("Home improvement financing", "/home-improvement-financing/"), ("Privacy policy", "/privacy/")], type="AboutPage",
)

MONEY = dict(
    path="/how-we-make-money/", crumbs=[HOME, ("How we make money", "/how-we-make-money/")], eyebrow="Transparency", h1="How AL Elite makes money",
    title="How AL Elite Makes Money | Lender & Partner Compensation Explained", meta="How AL Elite Financing is paid: lender referral fees and contractor partner arrangements, how that affects which lenders you see, and what it never affects. Free to homeowners and contractors.",
    answer="AL Elite is paid by lenders when we introduce a homeowner or contractor who goes on to take a loan, and by partner contractors for program services. Homeowners and contractors seeking financing never pay us. Compensation can affect which lenders we work with, but it does not affect the rate or terms a lender offers you, and we show you every matched lender's disclosures the same way.",
    prose="""<h2>Who pays us</h2><ul><li><strong>Lenders.</strong> When we introduce a borrower who takes a loan, the lender pays us a referral fee. The fee is paid by the lender from its own revenue; it is not added to your loan.</li><li><strong>Partner contractors.</strong> Contractors who join our partner program pay for program services. Ask us for the current partner terms.</li><!-- TODO: state exactly what partner contractors pay; must match contracted terms. --></ul>
<h2>What that affects</h2><p>Which lenders are in our network. We only work with lenders who pay for introductions, so you won't see every lender in America, and a lender that doesn't work with us may offer you a better deal. We tell you that plainly because it's true of every marketplace.</p>
<h2>What it doesn't affect</h2><ul><li>The rate, fees or terms a lender offers you. Those come from the lender's underwriting.</li><li>The order or prominence of lenders in your results. <span class="placeholder">[Confirm with counsel and product: if ranking is ever influenced by compensation, this must say so.]</span></li><li>Whether we'll tell you a lender's credit-check policy or disclosures. We show those the same way for every lender.</li></ul>
<h2>Why we publish this</h2><p>Because you're making a financial decision and you deserve to know the incentives of everyone in the room, including us.</p>""",
    faqs=[("Does AL Elite charge homeowners?", "No. Lenders pay us for introductions."), ("Does using AL Elite raise my interest rate?", "No. Referral fees are paid by the lender from its own revenue, not added to your loan. Lenders set rates on your credit profile and the product.")],
    related=[("About AL Elite", "/about/"), ("Home improvement financing", "/home-improvement-financing/"), ("Terms of use", "/terms/")],
)

def legal(path, name, h1, meta, answer, body):
    return dict(path=path, crumbs=[HOME, (name, path)], eyebrow="Legal", h1=h1, title=f"{name} | AL Elite Financing", meta=meta, answer=answer,
                prose=body + "<div class='verify'><strong>Counsel to complete before launch.</strong> This page is a structural placeholder listing the sections a compliant policy needs; it is not legal text.</div>",
                related=[("Privacy policy", "/privacy/"), ("Terms of use", "/terms/"), ("Accessibility", "/accessibility/"), ("Do not sell or share my information", "/do-not-sell/")], form=False, byline=False, noindex=True)

PRIVACY = legal("/privacy/", "Privacy policy", "Privacy policy", "AL Elite Financing privacy policy: what we collect, how we use and share it with lenders, your choices and rights, and how to contact us.",
    "This privacy policy explains what information AL Elite Financing collects when you use our site or submit a request, how we use it, when we share it with lenders and partner contractors, and the choices you have.",
    "<h2>Sections to include</h2><ul><li>Information we collect (form submissions, usage data, cookies)</li><li>How we use it (matching with lenders, communication, improvement)</li><li>When and with whom we share it (lenders, partner contractors, service providers) and that we do not sell personal information</li><li>Your choices (opt out of marketing, texts; access and deletion requests)</li><li>State-specific rights (California and other states with privacy laws)</li><li>Data security and retention</li><li>Children's privacy</li><li>Changes to this policy and contact details</li></ul>")

TERMS = legal("/terms/", "Terms of use", "Terms of use", "AL Elite Financing terms of use: the service is a lead-matching marketplace, not a lender; no guarantee of offers; disclaimers; limitation of liability; governing law.",
    "These terms govern your use of the AL Elite Financing website and matching service. AL Elite is not a lender and does not guarantee that any lender will make an offer.",
    "<h2>Sections to include</h2><ul><li>Nature of the service (matching, not lending; no broker relationship unless stated)</li><li>No guarantee of offers, rates or approval</li><li>Accuracy of information you provide</li><li>Consent to contact (TCPA language consistent with the form)</li><li>Intellectual property</li><li>Disclaimers and limitation of liability</li><li>Dispute resolution and governing law</li><li>Changes and contact</li></ul>")

ACCESS = legal("/accessibility/", "Accessibility", "Accessibility statement", "AL Elite Financing's commitment to an accessible website, the standards we work to, and how to report an accessibility problem.",
    "AL Elite Financing aims to make this website usable by everyone, including people using assistive technology. This statement describes the standard we work to and how to tell us about a problem.",
    "<h2>Sections to include</h2><ul><li>Conformance target (for example WCAG 2.2 AA)</li><li>Measures taken (semantic HTML, keyboard navigation, visible focus, color contrast, form labels and errors, reduced-motion support)</li><li>Known limitations</li><li>How to report a problem and expected response time</li></ul>")

DNS = legal("/do-not-sell/", "Do not sell or share my information", "Do not sell or share my personal information", "How to opt out of the sale or sharing of personal information with AL Elite Financing, for residents of states with privacy laws.",
    "Residents of certain states have the right to opt out of the sale or sharing of their personal information. This page explains how to exercise that right with AL Elite Financing.",
    "<h2>Sections to include</h2><ul><li>Statement of whether AL Elite sells or shares personal information as defined by applicable law (note: sharing with lenders to fulfil a request is generally a service purpose, but counsel must confirm)</li><li>Opt-out mechanism (form or email) and authorized agent process</li><li>Verification process and response timeline</li><li>Contact details</li></ul>")


import apply_pass as _ap
from lendflow_form import FORM as _LF
APPLY = dict(path="/apply/", crumbs=[("Home", "/"), ("Apply", "/apply/")], eyebrow="Apply",
    h1="Apply for home improvement financing",
    title="Apply for Home Improvement Financing | AL Elite",
    meta="Start your home improvement financing application online. AL Elite is a matching service, not a lender; offers and approvals come from the lender.",
    answer="Complete the short application below to start. AL Elite Financing is a matching service and not a lender, so any offer, rate and approval decision comes from the lender.",
    prose="<div style=\"margin:8px 0 24px\">" + _ap.EMBED + "</div><p><strong>Prefer to talk first?</strong> <a href='/book-a-call/'>Book a call with our team</a> and pick your own time.</p>" + _LF + "<p>Not ready to apply? Compare options first on our <a href='/home-improvement-financing/'>home improvement financing</a> page, or read <a href='/how-we-make-money/'>how AL Elite makes money</a>.</p>",
    related=[("Home improvement financing", "/home-improvement-financing/"), ("How we make money", "/how-we-make-money/"), ("Financing guides", "/blog/")],
    form=False, byline=False)
BOOK = dict(path="/book-a-call/", crumbs=[("Home", "/"), ("Book a call", "/book-a-call/")], eyebrow="Book a call",
    h1="Book a call with our financing team",
    title="Book a Financing Call | AL Elite Financing",
    meta="Pick a time that suits you and our team will call you about your financing options. AL Elite is a matching service, not a lender.",
    answer="Choose a 30-minute slot below and our team will call you to talk through your project and financing options. AL Elite Financing is a matching service, not a lender.",
    prose="<div class=\"calendly-inline-widget\" data-url=\"https://calendly.com/alelitefinancing/30min?hide_gdpr_banner=1&primary_color=b8893a\" style=\"min-width:300px;height:720px;margin:8px 0 24px\"></div><script src=\"https://assets.calendly.com/assets/external/widget.js\" async></script><p>Times are shown in your local time zone and you will be asked for a phone number so we know where to call. Prefer to start with an application? Use our <a href='/apply/'>financing application</a>, or compare options on the <a href='/home-improvement-financing/'>home improvement financing</a> page.</p>",
    related=[("Apply for financing", "/apply/"), ("How we make money", "/how-we-make-money/"), ("Financing guides", "/blog/")],
    form=False, byline=False)
TRUST_PAGES = [ABOUT, MONEY, PRIVACY, TERMS, ACCESS, DNS, APPLY, BOOK]  # /lender-network/ removed Oct 2026; 301 to /how-we-make-money/ in vercel.json
