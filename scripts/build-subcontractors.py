#!/usr/bin/env python3
"""Generates subcontractors/index.html and subcontractors/thanks/index.html.
Run from repo root: python3 scripts/build-subcontractors.py"""
import html, os

SITE = "https://myhighlandbuild.com"
TITLE = "Subcontractor Application | Highland Construction"
DESC = ("Apply to join Highland Construction's approved subcontractor list. We are building a list of reliable "
        "trades across Northern Indiana and Southern Michigan. Apply online; we review, check references, and send bid invites.")
OGALT = "Highland Construction logo on a teal background with the tagline Building Excellence Every Day"
e = html.escape

def head(title, desc, canon, depth, robots, crumbs):
    p = "../" * depth
    ld = ""
    if crumbs:
        items = ",\n".join(
            '    {\n      "@type": "ListItem",\n      "position": %d,\n      "name": "%s",\n      "item": "%s"\n    }' % (i + 1, n, u)
            for i, (n, u) in enumerate(crumbs))
        ld = ('  <script type="application/ld+json">\n{\n  "@context": "https://schema.org",\n  "@type": "BreadcrumbList",\n'
              '  "itemListElement": [\n%s\n  ]\n}\n  </script>\n' % items)
    og = ""
    if "noindex" not in robots:
        og = f'''  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Highland Construction">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{OGALT}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{SITE}/assets/og-image.png">
  <meta name="twitter:image:alt" content="{OGALT}">
'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#0F7462">
  <meta name="description" content="{e(desc)}">
  <title>{e(title)}</title>

  <link rel="icon" href="{p}assets/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <link rel="canonical" href="{canon}">

  <meta name="robots" content="{robots}">
{og}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Josefin+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}styles.css">
{ld}</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{p}index.html" aria-label="Highland Construction home">
        <img src="{p}assets/logo-144.webp" alt="" width="36" height="36">
        <span class="brand-name">Highland <span class="brand-rest">Construction</span></span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
        <span class="nav-toggle-bar"></span>
      </button>
      <nav id="site-nav" class="site-nav" aria-label="Primary">
        <a href="{p}roofing.html">Roofing</a>
        <a href="{p}financing.html">Financing</a>
        <a href="{p}index.html#services">Services</a>
        <a href="{p}index.html#work">Work</a>
        <a href="{p}index.html#about">About</a>
        <a href="{p}blog/">Blog</a>
        <a href="{p}subcontractors/"{' aria-current="page"' if depth == 1 else ''}>Subcontractors</a>
        <a href="{p}index.html#contact">Contact</a>
        <a href="tel:+15743765786" class="nav-call">Call Derek</a>
        <a href="tel:+12313840240" class="nav-call">Call David</a>
      </nav>
    </div>
  </header>
'''

def foot(depth):
    p = "../" * depth
    return f'''
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <img src="{p}assets/logo-144.webp" alt="" width="48" height="48">
      <p class="footer-name">Highland Construction</p>
      <p class="footer-tag">Building Excellence Every Day</p>
      <p class="footer-meta">Serving Northern Indiana and Southern Michigan</p>
      <p class="footer-legal">Michigan Licensed Builder · Fully Insured</p>
      <p class="footer-nav">
        <a href="{p}index.html">Home</a>
        <a href="{p}roofing.html">Roofing</a>
        <a href="{p}financing.html">Financing</a>
        <a href="{p}blog/">Blog</a>
        <a href="{p}subcontractors/">Subcontractors</a>
        <a href="{p}index.html#contact">Contact</a>
      </p>
      <p class="footer-email"><a href="mailto:info@myhighlandbuild.com">info@myhighlandbuild.com</a></p>
      <p class="footer-calls">
        <span class="footer-person">
          <a href="tel:+15743765786">Call Derek · 574.376.5786</a>
          <a href="mailto:derek@myhighlandbuild.com">derek@myhighlandbuild.com</a>
        </span>
        <span class="footer-person">
          <a href="tel:+12313840240">Call David · 231.384.0240</a>
          <a href="mailto:david@myhighlandbuild.com">david@myhighlandbuild.com</a>
        </span>
      </p>
      <p class="footer-copy">&copy; 2026 Highland Construction</p>
    </div>
  </footer>

  <script src="{'../' * depth}script.js"></script>
'''

# ---------- form helpers ----------
def inp(label, name, typ="text", req=False, auto=None, hint=None, ph=None, extra=""):
    i = "f-" + "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
    r = " required" if req else ""
    a = f' autocomplete="{auto}"' if auto else ""
    ph_ = f' placeholder="{e(ph)}"' if ph else ""
    lab = e(label) + (' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="optional">(optional)</span>')
    h = f'\n          <span class="field-hint">{hint}</span>' if hint else ""
    return f'''        <div class="field">
          <label for="{i}">{lab}</label>
          <input id="{i}" name="{e(name)}" type="{typ}"{a}{ph_}{r}{extra}>{h}
        </div>'''

def area(label, name, req=False, hint=None, ph=None):
    i = "f-" + "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
    r = " required" if req else ""
    lab = e(label) + (' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="optional">(optional)</span>')
    h = f'\n          <span class="field-hint">{hint}</span>' if hint else ""
    ph_ = f' placeholder="{e(ph)}"' if ph else ""
    return f'''        <div class="field">
          <label for="{i}">{lab}</label>
          <textarea id="{i}" name="{e(name)}" rows="3"{ph_}{r}></textarea>{h}
        </div>'''

def sel(label, name, opts, req=False, hint=None):
    i = "f-" + "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
    r = " required" if req else ""
    lab = e(label) + (' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="optional">(optional)</span>')
    o = "\n".join(f'            <option>{e(x)}</option>' for x in opts)
    h = f'\n          <span class="field-hint">{hint}</span>' if hint else ""
    return f'''        <div class="field">
          <label for="{i}">{lab}</label>
          <select id="{i}" name="{e(name)}"{r}>
            <option value="">Select one</option>
{o}
          </select>{h}
        </div>'''

def row(*cols):
    return '        <div class="field-row">\n' + "\n".join(cols) + '\n        </div>'

def checks(legend, name, opts, req=False, group=None, cols=True, hint=None):
    g = f' data-group="{group}"' if group else ""
    rq = ' data-required-group="true"' if req else ""
    lg = e(legend) + (' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="optional">(optional)</span>')
    h = f'\n        <p class="field-hint">{hint}</p>' if hint else ""
    boxes = "\n".join(
        f'          <label class="check"><input type="checkbox" name="{e(name)}" value="{e(o)}"><span>{e(o)}</span></label>'
        for o in opts)
    return f'''        <fieldset class="check-group"{g}{rq}>
          <legend>{lg}</legend>{h}
          <div class="check-grid{' check-grid-wide' if not cols else ''}">
{boxes}
          </div>
          <p class="group-error" hidden>Please choose at least one.</p>
        </fieldset>'''

def radios(legend, name, opts, req=False):
    lg = e(legend) + (' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="optional">(optional)</span>')
    r = " required" if req else ""
    boxes = "\n".join(
        f'          <label class="check"><input type="radio" name="{e(name)}" value="{e(o)}"{r}><span>{e(o)}</span></label>'
        for o in opts)
    return f'''        <fieldset class="check-group">
          <legend>{lg}</legend>
          <div class="check-grid check-grid-wide">
{boxes}
          </div>
        </fieldset>'''

def single_check(label, name, value="Yes", req=False, cls=""):
    r = " required" if req else ""
    return f'        <label class="check check-solo{cls}"><input type="checkbox" name="{e(name)}" value="{e(value)}"{r}><span>{label}</span></label>'

def fileup(label, name, hint=None, req=False):
    i = "f-" + "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
    h = f'\n          <span class="field-hint">{hint}</span>' if hint else ""
    lab = e(label) + (' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="optional">(optional)</span>')
    r = " required" if req else ""
    return f'''        <div class="field">
          <label for="{i}">{lab}</label>
          <input id="{i}" class="file-input" name="{e(name)}" type="file" accept=".pdf,.jpg,.jpeg,.png,.heic,.doc,.docx"{r}>{h}
        </div>'''

def section(num, title, intro, body):
    intro_html = f'\n        <p class="form-note">{intro}</p>' if intro else ""
    return f'''
      <section class="form-section" aria-labelledby="s{num}">
        <h3 id="s{num}"><span class="step">{num}</span> {e(title)}</h3>{intro_html}
{body}
      </section>'''

YN = ["Yes", "No"]
TRADES = ["Framing","Roofing","Siding","Gutters","Windows / doors","Drywall","Painting","Flooring","Tile","Finish carpentry / trim",
          "Cabinets / countertops","Concrete / flatwork","Foundations","Masonry","Excavation / site work","Demolition","Insulation",
          "HVAC","Plumbing","Electrical","Low voltage","Fire protection","Decks / fencing","Landscaping","Cleaning / dumpsters","Other"]

S = []
S.append(section(1, "Company", "We never collect a FEIN or Social Security number on this website. If your application moves forward, we will request a W-9 after review.", "\n".join([
    inp("Legal business name", "Company - Legal business name", req=True, auto="organization"),
    row(inp("DBA / trade name", "Company - DBA"),
        sel("Business type", "Company - Business type", ["Sole proprietor","LLC","Corporation","Partnership","Other"])),
    row(inp("Year established", "Company - Year established", "number", ph="e.g. 2010", extra=' min="1900" max="2026" inputmode="numeric"'),
        inp("Website", "Company - Website", "url", auto="url", ph="https://")),
    inp("Mailing address", "Company - Mailing address", req=True, auto="street-address"),
    row(inp("City", "Company - City", req=True, auto="address-level2"),
        inp("State", "Company - State", req=True, auto="address-level1", extra=' maxlength="2" placeholder="IN"'),
        inp("ZIP", "Company - ZIP", req=True, auto="postal-code", extra=' inputmode="numeric" maxlength="10"')),
    inp("Social media or Google Business profile link", "Company - Social / Google profile", "url", ph="https://"),
])))
S.append(section(2, "Primary contact", None, "\n".join([
    row(inp("Contact name", "Contact - Name", req=True, auto="name"),
        inp("Title / role", "Contact - Title", auto="organization-title")),
    row(inp("Mobile phone", "Contact - Mobile phone", "tel", req=True, auto="tel"),
        inp("Email", "Contact - Email", "email", req=True, auto="email")),
    sel("Preferred contact method", "Contact - Preferred method", ["Call","Text","Email"]),
    '        <p class="form-note form-note-strong">Secondary or field contact <span class="optional">(optional)</span></p>',
    row(inp("Name", "Secondary contact - Name"), inp("Role", "Secondary contact - Role")),
    row(inp("Phone", "Secondary contact - Phone", "tel"), inp("Email", "Secondary contact - Email", "email")),
])))
S.append(section(3, "Trades performed", None, "\n".join([
    checks("Trades you perform (check all that apply)", "Trades", TRADES, req=True, group="Trades performed"),
    inp("If you chose Other, tell us the trade", "Trades - Other trade"),
    row(inp("Primary trade", "Trades - Primary trade", req=True, ph="e.g. Roofing"),
        sel("Type of work", "Trades - Residential / commercial", ["Residential","Commercial","Both"])),
])))
S.append(section(4, "Work area", None, "\n".join([
    checks("States you will work in", "Work area - States", ["Indiana","Michigan","Other"], req=True, group="Work area - States", cols=False),
    inp("Other states (if any)", "Work area - Other states"),
    area("Counties or cities you serve", "Work area - Counties / cities", req=True, ph="e.g. Lake, Porter, LaPorte, St. Joseph, Berrien, Cass"),
    inp("Maximum travel distance (miles from your base)", "Work area - Max travel miles", "number", extra=' min="0" inputmode="numeric"'),
])))
S.append(section(5, "Licensing", "We do not assume a license is needed for every trade. Tell us what applies to you and we will confirm during review.", "\n".join([
    single_check("My trade does not require a license in the area I work", "License - Not required for my trade", "Yes"),
    '        <div class="license-fields">',
    row(inp("Trade license type", "License - Type", ph="e.g. Plumbing, Electrical, HVAC"),
        inp("License number", "License - Number")),
    row(inp("Issuing state", "License - Issuing state", extra=' maxlength="2" placeholder="IN"'),
        inp("Expiration date", "License - Expiration", "date")),
    inp("State contractor registration, if any (type and number)", "License - State contractor registration"),
    '        </div>',
])))
S.append(section(6, "Insurance", "Approved subcontractors must provide a certificate of insurance (COI) naming Highland Construction as additional insured. Typical minimums will be confirmed during review.", "\n".join([
    radios("Do you carry general liability insurance?", "Insurance - General liability", YN),
    inp("General liability carrier", "Insurance - GL carrier"),
    row(inp("Per-occurrence limit", "Insurance - GL per occurrence", ph="Your policy limit"),
        inp("Aggregate limit", "Insurance - GL aggregate", ph="Your policy limit")),
    inp("GL policy expiration", "Insurance - GL expiration", "date"),
    sel("Workers' compensation", "Insurance - Workers comp", ["Yes, we carry workers' comp","No employees (exempt, certificate on file)","No employees (exempt, no certificate)","No"]),
    inp("Workers' comp carrier and expiration date", "Insurance - Workers comp carrier / expiration"),
    row(sel("Commercial auto insurance", "Insurance - Commercial auto", ["Yes","No"]),
        inp("Auto policy expiration", "Insurance - Auto expiration", "date")),
    row(sel("Umbrella / excess liability", "Insurance - Umbrella", ["Yes","No"]),
        inp("Umbrella policy expiration", "Insurance - Umbrella expiration", "date")),
])))
S.append(section(7, "Crew & capacity", None, "\n".join([
    row(inp("Employees / field crew size", "Crew - Employees / field crew", "number", extra=' min="0" inputmode="numeric"'),
        sel("Do you use your own subcontractors?", "Crew - Uses own subs", YN)),
    row(inp("Typical job size range", "Crew - Typical job size", ph="e.g. small repairs to whole-house"),
        inp("Current availability / lead time", "Crew - Availability / lead time", ph="e.g. 2 weeks")),
    area("Equipment you own", "Crew - Equipment owned", ph="e.g. lifts, trailers, excavator, scaffolding"),
    sel("Bilingual crew members", "Crew - Bilingual", ["No","Yes, Spanish","Yes, other language"]),
])))
S.append(section(8, "Safety", None, "\n".join([
    row(sel("Do crew members hold OSHA 10 or OSHA 30 cards?", "Safety - OSHA card holders", ["None","OSHA 10","OSHA 30","Both"]),
        sel("Written safety program", "Safety - Written program", YN)),
    row(inp("EMR (experience modification rate), if known", "Safety - EMR"),
        sel("Fall protection training", "Safety - Fall protection training", YN)),
    sel("EPA lead-safe (RRP) certification, needed for pre-1978 homes", "Safety - EPA RRP certified", ["Yes, certified firm and renovator","Renovator only","No"]),
    radios("OSHA citations or recordable incidents in the last 3 years?", "Safety - OSHA citations / recordables (3 yrs)", YN),
    area("If yes, please explain", "Safety - Explanation"),
])))
S.append(section(9, "Experience & references", "We may contact your references. Please let them know to expect a call.", "\n".join([
    inp("Years in your trade", "Experience - Years in trade", "number", extra=' min="0" inputmode="numeric"'),
    inp("Link to portfolio or photos", "Experience - Portfolio link", "url", ph="https://"),
] + [
    f'        <fieldset class="ref-group">\n          <legend>Reference {n} <span class=\"optional\">(optional, but encouraged)</span></legend>\n' +
    row(inp("Name", f"Reference {n} - Name", req=False),
        inp("Company or relationship", f"Reference {n} - Company / relationship")) + "\n" +
    row(inp("Phone", f"Reference {n} - Phone", "tel", req=False),
        inp("Email", f"Reference {n} - Email", "email")) + "\n" +
    inp("Project type", f"Reference {n} - Project type") + "\n        </fieldset>"
    for n in (1, 2, 3)
])))
S.append(section(10, "Business & financial", None, "\n".join([
    row(sel("Payment terms preference", "Business - Payment terms preference", ["Weekly","Per milestone","Net 15","Net 30","Open to discuss"]),
        sel("Do you accept lien waivers?", "Business - Accepts lien waivers", YN)),
    row(sel("Able to provide a W-9?", "Business - Can provide W-9", YN),
        inp("Bonding capacity", "Business - Bonding capacity", ph="If applicable")),
    radios("Any liens, lawsuits, or bankruptcies in the last 5 years?", "Business - Liens / lawsuits / bankruptcies (5 yrs)", YN),
    area("If yes, please explain", "Business - Explanation"),
])))
S.append(section(11, "Documents", "Your certificate of insurance and your workers' comp certificate (or exemption certificate) are required. Do <strong>not</strong> upload a W-9 or anything with a Social Security number or FEIN; we will request a W-9 securely after review. Approved subs must provide a COI naming Highland Construction as additional insured. Accepted files: PDF, JPG, PNG, HEIC, DOC. Total upload size limit is 10 MB. If a file is too large, email it to <a href=\"mailto:info@myhighlandbuild.com\">info@myhighlandbuild.com</a> instead.", "\n".join([
    fileup("Certificate of insurance (COI) / general liability certificate", "Upload - COI / general liability certificate", req=True),
    fileup("Workers' comp certificate or exemption certificate", "Upload - Workers comp certificate or exemption certificate", req=True),
    fileup("License (if you have one)", "Upload - License"),
    fileup("Photos of past work", "Upload - Photos"),
])))
S.append(section(12, "Certification", None, "\n".join([
    single_check("I certify the information above is accurate and complete to the best of my knowledge.", "Certification - Accurate", "Agreed", req=True),
    single_check("I consent to Highland Construction contacting my references and verifying my license and insurance.", "Certification - Consent to checks", "Agreed", req=True),
])))

form = f'''
        <form id="sub-form" class="sub-form" action="https://formsubmit.co/info@myhighlandbuild.com" method="POST" enctype="multipart/form-data">
          <input type="hidden" name="_subject" value="New subcontractor application - Highland Construction">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_captcha" value="true">
          <input type="hidden" name="_next" value="{SITE}/subcontractors/thanks/">
          <input type="hidden" name="_replyto" id="f-replyto" value="">
          <div class="hp" aria-hidden="true">
            <label for="f-honey">Leave this field empty</label>
            <input id="f-honey" name="_honey" type="text" tabindex="-1" autocomplete="off">
          </div>
{"".join(S)}

          <div class="sub-submit">
            <button class="btn btn-primary" type="submit" id="sub-submit">Submit application</button>
            <p class="form-note">Submitting an application does not guarantee approval, work, or bid invitations. You may be asked to complete a quick spam check after you press Submit.</p>
            <p class="form-error" id="sub-error" role="alert" hidden></p>
          </div>
        </form>
'''

main = f'''
  <main id="main">
    <header class="page-hero">
      <div class="wrap">
        <p class="crumbs"><a href="../index.html">Home</a> / Subcontractors</p>
        <h1>Subcontractor Application</h1>
        <p class="hero-lead">Highland Construction is building a list of reliable subcontractors across Northern Indiana and Southern Michigan. If you do good work, show up, and keep your paperwork in order, we would like to hear from you.</p>
      </div>
    </header>

    <section class="section section-cream">
      <div class="wrap">
        <h2>How it works</h2>
        <ol class="sub-steps">
          <li><strong>Apply.</strong> Fill out the form below. It takes about 10 to 15 minutes.</li>
          <li><strong>We review.</strong> Derek and David look over every application.</li>
          <li><strong>We follow up.</strong> We may call your references and ask for documents such as your certificate of insurance and license.</li>
          <li><strong>Approved subs get bid invites.</strong> Subcontractors who are approved are added to our list and invited to bid on projects that fit their trade and area.</li>
        </ol>
        <p class="legal-note">Applying does not guarantee approval, and being on our list does not guarantee any amount of work or particular payment terms. Questions? Call <a href="tel:+15743765786">Derek · 574.376.5786</a> or <a href="tel:+12313840240">David · 231.384.0240</a>, or email <a href="mailto:info@myhighlandbuild.com">info@myhighlandbuild.com</a>.</p>

        <div class="quote-block sub-block">
          <h2 class="quote-heading">Apply to join our list</h2>
          <p class="form-legend"><span class="req" aria-hidden="true">*</span> Required</p>
          <p class="form-note">Everything else is optional. Please do not enter Social Security numbers, FEINs, or bank details here.</p>
{form}
        </div>
      </div>
    </section>
  </main>
'''

crumbs = [("Home", SITE + "/"), ("Subcontractors", SITE + "/subcontractors/")]
page = head(TITLE, DESC, SITE + "/subcontractors/", 1, "index, follow, max-image-preview:large", crumbs) + main + foot(1).replace(
    '<script src="../script.js"></script>', '<script src="../script.js"></script>\n  <script src="form.js"></script>') + "</body>\n</html>\n"
open("subcontractors/index.html", "w").write(page)

# thanks page
T = "Application received | Highland Construction"
TD = "Thank you for applying to Highland Construction's subcontractor list."
tmain = '''
  <main id="main">
    <header class="page-hero">
      <div class="wrap">
        <p class="crumbs"><a href="../../index.html">Home</a> / <a href="../">Subcontractors</a> / Thank you</p>
        <h1>Thank you for applying</h1>
        <p class="hero-lead">Your application is in. Derek and David will review it.</p>
      </div>
    </header>

    <section class="section section-cream">
      <div class="wrap prose">
        <p>If your application is a fit, we may call your references and email you to request documents, such as your certificate of insurance, license, and a W-9. Approved subcontractors are added to our list and invited to bid on projects that match their trade and area.</p>
        <p>We review every application, but we cannot promise a reply timeline, approval, or any amount of work.</p>
        <p class="section-actions">
          <a class="btn btn-primary" href="../../index.html">Back to home</a>
          <a class="btn btn-ghost btn-on-cream" href="tel:+15743765786">Call Derek · 574.376.5786</a>
          <a class="btn btn-ghost btn-on-cream" href="tel:+12313840240">Call David · 231.384.0240</a>
        </p>
      </div>
    </section>
  </main>
'''
tpage = head(T, TD, SITE + "/subcontractors/thanks/", 2, "noindex, nofollow", None) + tmain + foot(2) + "</body>\n</html>\n"
open("subcontractors/thanks/index.html", "w").write(tpage)
print("ok")
