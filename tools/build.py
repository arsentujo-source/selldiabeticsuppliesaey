import os, json, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.selldiabeticsuppliesaey.com"
NAME = "Sell Diabetic Supplies AEY"
PHONE = "(818) 381-6358"
TEL = "tel:8183816358"
EMAIL = "sales@selldiabeticsuppliesaey.com"
FORM = "https://api.web3forms.com/submit"
ACCESS_KEY = "68bb60e7-7fbe-4b50-b588-2bf3da87cb55"
CSSV = hashlib.md5(open(os.path.join(ROOT, "assets", "style.css"), "rb").read()).hexdigest()[:8]

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
FAVICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230f172a'/%3E%3Ctext x='32' y='45' font-family='Arial' font-weight='700' font-size='38' text-anchor='middle' fill='%23facc15'%3E$%3C/text%3E%3C/svg%3E"

LD = {
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "name": NAME, "url": SITE + "/", "telephone": "+1-818-381-6358", "email": EMAIL,
  "description": "We buy diabetic test strips, CGM sensors such as Dexcom and FreeStyle Libre, and Omnipod pods for cash in Los Angeles. Meet us or schedule a pickup in LA. Open 8am to 8pm daily.",
  "areaServed": {"@type": "AdministrativeArea", "name": "Los Angeles County, CA"},
  "address": {"@type": "PostalAddress", "addressLocality": "Los Angeles", "addressRegion": "CA", "addressCountry": "US"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "opens": "08:00", "closes": "20:00"}],
}

CUR = ' aria-current="page"'
NAV = [("/", "Home"), ("/submit/", "Submit Supplies"), ("/#buy", "What We Buy"), ("/#how", "How It Works"),
       ("/#faq", "FAQ"), ("/contact/", "Contact")]

def head(title, desc, path, extra=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0f172a">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700;9..40,800&display=swap">
<link rel="stylesheet" href="/assets/style.css?v={CSSV}">
{extra}</head>
<body>
'''

def header(active):
    links = "\n      ".join(f'<a href="{h}"{CUR if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="topbar">
  <div class="wrap">
    <span><span class="dot"></span><b>Open today 8am – 8pm</b> · We buy diabetic supplies for cash</span>
    <span class="right">Meetups &amp; pickups in LA · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
  </div>
</div>
<header>
  <div class="wrap">
    <a class="logo" href="/"><span class="mark">$</span><span><strong>Sell Diabetic Supplies AEY</strong><small>Cash for diabetic supplies · Los Angeles</small></span></a>
    <nav class="main" aria-label="Main">
      {links}
    </nav>
    <div class="hcall">
      <div class="num"><small>CALL OR TEXT</small><a href="{TEL}">{PHONE}</a></div>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now</a>
    </div>
  </div>
</header>
'''

FINAL = f'''<section class="final">
  <div class="wrap">
    <div><h2>Have Extra Diabetic Supplies? We're Buying.</h2><p>Open 8am – 8pm daily. Call or text for a free cash offer.</p></div>
    <a class="btn" href="{TEL}">Call {PHONE}</a>
  </div>
</section>
'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div><h4>{NAME}</h4><p>We buy unused diabetic test strips, CGM sensors and Omnipod pods for cash in Los Angeles. Meet us or schedule a pickup in LA and get paid in cash.</p></div>
    <div><h4>Quick links</h4><ul><li><a href="/">Home</a></li><li><a href="/submit/">Submit Supplies</a></li><li><a href="/#faq">FAQ</a></li><li><a href="/contact/">Contact</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>8am – 8pm daily</li><li>Meetups &amp; pickups in LA</li></ul></div>
    <div class="copy"><span>© <span id="yr">2026</span> {NAME}. All rights reserved.</span><span><a href="/privacy/">Privacy Policy</a> · <a href="/terms/">Terms of Service</a></span></div>
  </div>
</footer>
<div class="mobilecall"><a class="btn btn-red" href="{TEL}">Call Now</a><a class="btn btn-navy" href="/submit/">Get Offer</a></div>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
</body>
</html>
'''

def hidden(subject):
    return f'''<input type="hidden" name="access_key" value="{ACCESS_KEY}">
        <input type="hidden" name="subject" value="{subject}">
        <input type="hidden" name="from_name" value="selldiabeticsuppliesaey.com">
        <input type="hidden" name="redirect" value="{SITE}/thanks/">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'''

def offer_form(title_tag="h3", title="Get Your Free Cash Offer"):
    return f'''<form class="formcard" action="{FORM}" method="POST">
      <{title_tag} style="font-size:1.25rem;color:var(--navy)">{title}</{title_tag}>
      <p class="sub">Tell us what you have and we'll call or text you back with an offer. Prefer to talk? Call <a href="{TEL}" style="color:var(--red);font-weight:700">{PHONE}</a>.</p>
      {hidden("New supplies submission - selldiabeticsuppliesaey.com")}
      <div class="grid2">
        <div class="field"><label for="f-name">Name <span class="req">*</span></label><input id="f-name" name="Name" autocomplete="name" placeholder="Your name" required></div>
        <div class="field"><label for="f-phone">Phone number <span class="req">*</span></label><input id="f-phone" name="Phone" type="tel" autocomplete="tel" placeholder="(323) 555-0147" required></div>
        <div class="field"><label for="f-type">What are you selling? <span class="req">*</span></label><select id="f-type" name="Type" required><option value="" disabled selected>Select one</option><option>Test strips</option><option>Dexcom sensors</option><option>FreeStyle Libre sensors</option><option>Other CGM sensors</option><option>Omnipod pods</option><option>A mix of supplies</option></select></div>
        <div class="field"><label for="f-city">City or ZIP</label><input id="f-city" name="City or ZIP" placeholder="e.g. Van Nuys or 91405"></div>
      </div>
      <div class="field"><label for="f-items">Items, quantities and expiration dates <span class="req">*</span></label><textarea id="f-items" name="Items" rows="4" placeholder="e.g. 10 boxes OneTouch Ultra 100ct, exp. 08/2027 · 6 Dexcom G7 sensors, exp. 03/2027" required></textarea></div>
      <button class="btn btn-red" type="submit">Get My Offer</button>
      <p class="fine" style="text-align:center">We'll call or text you back. Your info is only used for your offer.</p>
    </form>'''

def write(path, html):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)

def art(bg, svg):
    return f'<div class="art" style="background:{bg}"><svg viewBox="0 0 100 100" aria-hidden="true">{svg}</svg></div>'

STRIPS = '<rect x="22" y="20" width="56" height="64" rx="6" fill="#0f172a"/><rect x="28" y="28" width="44" height="18" rx="3" fill="#dbeafe"/><rect x="34" y="54" width="6" height="22" rx="2" fill="#facc15"/><rect x="47" y="54" width="6" height="22" rx="2" fill="#facc15"/><rect x="60" y="54" width="6" height="22" rx="2" fill="#facc15"/>'
CGM = '<circle cx="50" cy="50" r="30" fill="#0f172a"/><circle cx="50" cy="50" r="21" fill="#dbeafe"/><circle cx="50" cy="50" r="7" fill="#2563eb"/>'
OVAL = '<rect x="24" y="32" width="52" height="36" rx="18" fill="#0f172a"/><rect x="31" y="39" width="38" height="22" rx="11" fill="#dbeafe"/><circle cx="50" cy="50" r="5" fill="#2563eb"/>'

FAQ = [
  ("What do you buy?", "Diabetic test strips, CGM sensors including Dexcom and FreeStyle Libre, and Omnipod 5 and Omnipod DASH pods. Not sure about an item? Call or text us and ask."),
  ("How do I get an offer?", "Call or text us, or fill out the form with the items, quantities and expiration dates. We'll get back to you with a cash offer."),
  ("How do I get my supplies to you?", "We meet you in Los Angeles or pick up your supplies in LA. We'll set a time and place that works for you."),
  ("How do I get paid?", "In cash, at the meetup or pickup."),
  ("What information should I send?", "The brand and product name, how many boxes or sensors you have, and the expiration date on each. Photos of the boxes help us make an accurate offer."),
  ("Do I have to accept the offer?", "No. Offers are free and there's no obligation."),
  ("What are your hours?", "8am to 8pm, every day of the week."),
]
faq_html = "\n      ".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ))
FAQ_LD = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}

home = head("Sell Diabetic Test Strips & CGM Sensors for Cash in Los Angeles | Sell Diabetic Supplies AEY",
            "Sell unused diabetic test strips, Dexcom and FreeStyle Libre CGM sensors and Omnipod pods for cash in Los Angeles. Free offer. Meet us or schedule a pickup in LA. Call (818) 381-6358.",
            "/", f'<script type="application/ld+json">{json.dumps(LD)}</script>\n<script type="application/ld+json">{json.dumps(FAQ_LD)}</script>\n') + header("/") + f'''
<main id="top">
<section class="hero">
  <div class="wrap">
    <div>
      <span class="pill">💵 Cash for diabetic supplies · Los Angeles, CA · Meetups &amp; pickups</span>
      <h1>Sell Your Diabetic Test Strips &amp; CGM Sensors for Cash in <em>Los Angeles, CA</em></h1>
      <p class="lede">Have extra test strips, Dexcom or FreeStyle Libre sensors, or Omnipod pods you don't need? We buy them for cash. Tell us what you have, get a free offer, and get paid in cash when we meet or pick up in LA.</p>
      <div class="ctas">
        <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now: {PHONE}</a>
        <a class="btn btn-ghost" href="/submit/">Get a Free Offer</a>
      </div>
      <div class="badges">
        <div class="badge"><div style="width:28px;height:28px;border-radius:50%;background:var(--navy);color:var(--gold);display:grid;place-items:center;font-weight:800">✓</div><div><b>Free</b><span class="sm">No-obligation offer</span></div></div>
        <div class="badge"><div style="width:28px;height:28px;border-radius:50%;background:var(--navy);color:var(--gold);display:grid;place-items:center;font-weight:800">✓</div><div><b>Local</b><span class="sm">Meetups &amp; pickups in LA</span></div></div>
      </div>
    </div>
    <div class="card-est">
      <h2 style="font-size:1.25rem;color:var(--navy)">Want to sell your supplies?</h2>
      <p class="sub">Talk to a real person. Call or text us any day, 8am to 8pm.</p>
      <p style="font-size:1.9rem;font-weight:800;color:var(--navy);margin-top:1rem;font-variant-numeric:tabular-nums">{PHONE}</p>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now</a>
      <a class="btn btn-navy" href="/submit/" style="margin-top:.6rem">Get a Free Offer Online</a>
      <ul class="checks">
        <li>Diabetic test strips</li>
        <li>Dexcom sensors</li>
        <li>FreeStyle Libre sensors</li>
        <li>Omnipod 5 &amp; DASH pods</li>
        <li>Paid in cash at the meetup or pickup</li>
        <li>Meetups &amp; pickups in Los Angeles</li>
      </ul>
    </div>
  </div>
</section>

<section class="sec soft" id="buy">
  <div class="wrap">
    <div class="sechead center" style="text-align:center">
      <p class="kicker">What we buy</p>
      <h2>Diabetic Supplies We Buy in Los Angeles, CA</h2>
      <p>We buy diabetic test strips, CGM sensors and Omnipod pods directly from you. Not sure about an item? Call or text and ask.</p>
    </div>
    <div class="cards cards4">
      <article class="svc"><div class="art" style="background:#ffffff"><img src="/assets/test-strips.webp" alt="FreeStyle Lite test strips box" width="541" height="560" loading="lazy" style="width:48%;height:auto;display:block"></div>
        <div class="body"><h3>Test Strips</h3><p>Boxes of blood glucose test strips. Tell us the brand, box count and expiration dates.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#ffffff"><img src="/assets/dexcom-g7.webp" alt="Dexcom G7 sensor box" width="560" height="560" loading="lazy" style="width:50%;height:auto;display:block"></div>
        <div class="body"><h3>Dexcom Sensors</h3><p>Dexcom CGM sensors. Tell us the model, how many you have and the expiration dates.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#ffffff"><img src="/assets/libre-3-plus.webp" alt="FreeStyle Libre 3 Plus sensor box" width="504" height="560" loading="lazy" style="width:45%;height:auto;display:block"></div>
        <div class="body"><h3>FreeStyle Libre Sensors</h3><p>FreeStyle Libre CGM sensors. Tell us the model, how many you have and the expiration dates.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#ffffff;display:flex;justify-content:center;align-items:center;gap:4%"><img src="/assets/omnipod-5.webp" alt="Omnipod 5 pods box" width="480" height="473" loading="lazy" style="width:42%;height:auto;display:block"><img src="/assets/omnipod-dash.webp" alt="Omnipod DASH pods box" width="480" height="457" loading="lazy" style="width:42%;height:auto;display:block"></div>
        <div class="body"><h3>Omnipod Pods</h3><p>Omnipod 5 and Omnipod DASH pods. Tell us the model, how many boxes you have and the expiration dates.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
    </div>
  </div>
</section>

<section class="dark" id="sell">
  <div class="wrap">
    <div>
      <p class="kicker">Don't let them expire</p>
      <h2>Ready to Sell Your Diabetic Supplies?</h2>
      <p class="lede">Unused supplies lose value as they get closer to their expiration date. Send us what you have today and get a free cash offer.</p>
      <p style="font-weight:700;margin-top:1.6rem">Good times to sell:</p>
      <div class="signs">
        <div class="sign"><i>!</i><div><b>You switched to a CGM</b><span>Sell the test strips you no longer use.</span></div></div>
        <div class="sign"><i>!</i><div><b>You changed devices</b><span>Sell sensors for a system you stopped using.</span></div></div>
        <div class="sign"><i>!</i><div><b>You have extra boxes</b><span>Turn the supplies piling up at home into cash.</span></div></div>
      </div>
      <a class="btn btn-red" href="{TEL}" style="margin-top:2rem">Call {PHONE}</a>
    </div>
    {offer_form()}
  </div>
</section>

<section class="sec" id="how">
  <div class="wrap">
    <div class="sechead center" style="text-align:center">
      <p class="kicker">How it works</p>
      <h2>How Selling Your Supplies Works</h2>
      <p>Simple, local and no obligation.</p>
    </div>
    <div class="process">
      <div class="proc"><h3>Tell us what you have</h3><p>Call, text or fill out the form with the items, quantities and expiration dates. Photos help.</p></div>
      <div class="proc"><h3>Get your offer</h3><p>We review your list and send you a cash offer. It's free, with no obligation.</p></div>
      <div class="proc"><h3>Meet up or pickup</h3><p>Meet us in Los Angeles, or we pick up your supplies in LA at a time that works for you.</p></div>
      <div class="proc"><h3>Get paid</h3><p>We check the supplies and pay you in cash on the spot.</p></div>
    </div>
  </div>
</section>

<section class="sec soft" id="faq">
  <div class="wrap">
    <div class="sechead">
      <p class="kicker">FAQ</p>
      <h2>Questions About Selling Diabetic Supplies</h2>
    </div>
    <div class="faq">
      {faq_html}
    </div>
  </div>
</section>
''' + FINAL + "</main>\n" + FOOTER
write("/", home)

submit = head(f"Submit Your Diabetic Supplies for a Free Cash Offer | {NAME}",
              "Tell us what diabetic test strips or CGM sensors you have and get a free cash offer. Meetups and pickups in Los Angeles.",
              "/submit/") + header("/submit/") + f'''
<main>
<section class="pagehero"><div class="wrap">
  <p class="kicker" style="color:var(--gold)">Free offer</p>
  <h1>Submit Your Supplies</h1>
  <p>Fill out the form below to get a free cash offer for your diabetic supplies. We'll review it and get back to you.</p>
</div></section>
<section class="sec soft">
  <div class="wrap twocol">
    {offer_form("h2", "Your supplies")}
    <aside class="panel dark">
      <h2>Prefer to call?</h2>
      <p style="margin-top:.4rem">Skip the form and get an offer over the phone.</p>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call {PHONE}</a>
      <div class="info">
        <div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div>
        <div><small>Hours</small><b>8am – 8pm daily</b></div>
        <div><small>Location</small><b>Los Angeles, CA</b><span>Meetups &amp; pickups in LA</span></div>
      </div>
    </aside>
  </div>
</section>
</main>
''' + FOOTER
write("/submit/", submit)

contact = head(f"Contact Us | {NAME}",
               "Questions about selling diabetic supplies in Los Angeles? Call or text (818) 381-6358, email us, or send a message.",
               "/contact/") + header("/contact/") + f'''
<main>
<section class="pagehero"><div class="wrap">
  <p class="kicker" style="color:var(--gold)">Contact</p>
  <h1>Get in Touch</h1>
  <p>Have questions about selling your supplies? Send us a message. For the fastest answer, call or text.</p>
</div></section>
<section class="sec soft">
  <div class="wrap twocol">
    <form class="formcard" action="{FORM}" method="POST">
      <h2 style="font-size:1.25rem;color:var(--navy)">Send us a message</h2>
      {hidden("New message - selldiabeticsuppliesaey.com")}
      <div class="grid2">
        <div class="field"><label for="c-name">Name <span class="req">*</span></label><input id="c-name" name="Name" autocomplete="name" placeholder="Your name" required></div>
        <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="Phone" type="tel" autocomplete="tel" placeholder="(323) 555-0147"></div>
      </div>
      <div class="field"><label for="c-email">Email <span class="req">*</span></label><input id="c-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required></div>
      <div class="field"><label for="c-msg">Message <span class="req">*</span></label><textarea id="c-msg" name="Message" rows="5" placeholder="How can we help you?" required></textarea></div>
      <button class="btn btn-red" type="submit">Send Message</button>
    </form>
    <aside class="panel dark">
      <h2>Contact information</h2>
      <div class="info">
        <div><small>Phone</small><b><a href="{TEL}">{PHONE}</a></b><span>Call or text</span></div>
        <div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div>
        <div><small>Location</small><b>Los Angeles, CA</b><span>Meetups &amp; pickups in LA</span></div>
        <div><small>Business hours</small><b>Every day</b><span>8:00 AM – 8:00 PM</span></div>
      </div>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now</a>
    </aside>
  </div>
</section>
</main>
''' + FOOTER
write("/contact/", contact)

thanks = head(f"Thank You | {NAME}", "We received your request.", "/thanks/", '<meta name="robots" content="noindex">\n') + header("") + f'''
<main class="thanks"><div class="wrap">
  <div class="ok">✓</div>
  <h1 style="font-size:2.2rem;color:var(--navy)">Thanks! We got your request.</h1>
  <p style="color:var(--muted);max-width:32rem">We'll call or text you back soon. Need an answer sooner? Call or text us now.</p>
  <div style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center"><a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call {PHONE}</a><a class="btn btn-navy" href="/">Back to Home</a></div>
</div></main>
''' + FOOTER
write("/thanks/", thanks)

def prose_page(path, title, desc, body):
    return head(f"{title} | {NAME}", desc, path) + header("") + f'''
<main>
<section class="pagehero"><div class="wrap"><h1>{title}</h1><p>Last updated: December 17, 2026</p></div></section>
<section class="sec"><div class="wrap"><div class="prose">{body}</div></div></section>
</main>
''' + FOOTER

privacy_body = f'''
<p>{NAME} ("we", "us") buys diabetic supplies in the Los Angeles area. This policy explains what information we collect through selldiabeticsuppliesaey.com and how we use it.</p>
<h2>Information we collect</h2>
<ul><li>Details you send us in our forms: your name, phone number, email address, city or ZIP code, and the supplies you want to sell.</li><li>Messages you send us by phone, text or email.</li></ul>
<p>We do not ask for medical records or prescription information. Please don't send it.</p>
<h2>How we use it</h2>
<ul><li>To review your supplies and send you an offer.</li><li>To contact you about your offer and arrange a meetup or pickup.</li></ul>
<h2>Sharing</h2>
<p>We do not sell your personal information. Form submissions are delivered to us by email through a form service (Web3Forms). We may share information when required by law.</p>
<h2>Your choices</h2>
<p>You can ask us to see, correct or delete the personal information we hold about you. California residents have these rights under the California Consumer Privacy Act (CCPA).</p>
<h2>Contact</h2>
<p>Questions about this policy? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}.</p>'''
write("/privacy/", prose_page("/privacy/", "Privacy Policy", f"How {NAME} collects and uses your information.", privacy_body))

terms_body = f'''
<p>These terms apply to your use of selldiabeticsuppliesaey.com and to selling supplies to {NAME} ("we", "us").</p>
<h2>Offers</h2>
<ul><li>Offers are free and you are never obligated to accept one.</li><li>Offers are based on the information you provide. The final price is confirmed when we check the supplies in person, and it may change if they differ from what was described.</li></ul>
<h2>Your supplies</h2>
<ul><li>You must be the legal owner of the supplies you sell.</li><li>We may decline any item.</li></ul>
<h2>Meetups and pickups</h2>
<p>Sales are completed in person in Los Angeles, at a meetup or a pickup we arrange with you. We pay in cash when the sale is completed.</p>
<h2>Website</h2>
<p>We try to keep the information on this website accurate, but it may change without notice. This website is provided as is.</p>
<h2>Contact</h2>
<p>Questions about these terms? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}.</p>'''
write("/terms/", prose_page("/terms/", "Terms of Service", f"Terms for using selldiabeticsuppliesaey.com and selling supplies to {NAME}.", terms_body))

# Old Horizons URLs -> new pages
for old, new in [("/about/", "/"), ("/faq/", "/#faq"), ("/admin-login/", "/")]:
    write(old, f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={new}"><a href="{new}">Continue</a>')

nf = head(f"Page Not Found | {NAME}", "This page doesn't exist.", "/404.html", '<meta name="robots" content="noindex">\n') + header("") + f'''
<main class="thanks"><div class="wrap">
  <div class="ok">?</div>
  <h1 style="font-size:2.2rem;color:var(--navy)">Page not found</h1>
  <p style="color:var(--muted)">This page doesn't exist. Head back home, or call us if you want to sell supplies.</p>
  <div style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center"><a class="btn btn-navy" href="/">Back to Home</a><a class="btn btn-red" href="{TEL}">Call {PHONE}</a></div>
</div></main>
''' + FOOTER
open(os.path.join(ROOT, "404.html"), "w").write(nf)

open(os.path.join(ROOT, "CNAME"), "w").write("www.selldiabeticsuppliesaey.com\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/submit/", "/contact/", "/privacy/", "/terms/"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-17</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
open(os.path.join(ROOT, "README.md"), "w").write(f"# selldiabeticsuppliesaey.com\n\nStatic website for {NAME}. Plain HTML + CSS.\n\n- Edit `tools/build.py`, then run `python3 tools/build.py` to regenerate every page\n- Styles: `assets/style.css`\n- Forms post to Web3Forms\n- Hosted on GitHub Pages (`CNAME` sets the custom domain)\n")
print("built")
