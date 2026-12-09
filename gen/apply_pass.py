"""Dec 9 2026: Lendflow financing application embed on the home improvement financing page.
The two embed lines are the client's, copied exactly. The Apply Now button in the hero jumps to #apply."""

EMBED = """<div id="container" style="max-width: 550px; min-width: 300px; height: 500px;"></div>
<script src="https://iw.lendflow.com/js/lendflow-loader.js?env=a2c0b197bb4e41b78f7791c1a9fad7dd&viewProduct=1&brandId=2401&workflowTemplateId=99d41662-5483-4108-9d20-15424e3c01a3&emailTemplateId=801&consentTemplateId=01J7KJRV8Y9BBJWDGAAGYP4849&destination[mode]=bp&destination[url]=https://borrower.lendflow.com/?token=borrower-platform-f2d6fcc6bcd34099a4ee023ba3550bb2&branding=2401&destination[script_url]=https://borrower.lendflow.com/lfbp.js?token=borrower-platform-f2d6fcc6bcd34099a4ee023ba3550bb2&branding=2401&targetId=container" defer></script>"""

SECTION = """<section class="apply" id="apply" aria-labelledby="apply-h" style="scroll-margin-top:96px;padding:48px 0"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Apply</p><h2 id="apply-h">Start your financing application</h2></div>
<p style="max-width:62ch">Complete the application below through our lending platform partner. AL Elite Financing is a matching service and not a lender; any offer, rate and approval decision comes from the lender, not from us.</p>
<div style="margin-top:20px">""" + EMBED + """</div>
</div></section>"""

PATH = "/home-improvement-financing/"

def apply(P):
    p = P.get(PATH)
    if not p:
        print("apply_pass: missing", PATH)
        return
    p["apply_html"] = SECTION
    p["cta_btn"] = "Apply now"
    p["cta_href"] = "#apply"
    p["cta_h"] = "Ready to apply?"
    p["cta_p"] = "Apply online in a few minutes. We are a matching service, not a lender."
