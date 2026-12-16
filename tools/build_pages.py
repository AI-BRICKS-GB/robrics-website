#!/usr/bin/env python3
"""Writes every page of robrics.ai. Edit the copy here, then run from the repo root:  python3 tools/build_pages.py .
The pages share one header and footer, so change them here rather than in the HTML files."""
import sys, os, html

OUT = sys.argv[1]
SITE = "https://robrics.ai"
E = html.escape

import hashlib
import json
def _ver(path):
    with open(os.path.join(OUT, path), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]
CSS_V = _ver("assets/css/site.css")
JS_V = _ver("assets/js/site.js")

ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "Robrics",
       "legalName": "Robrics Limited", "alternateName": ["Robrics AI", "Robrics Ltd"], "url": SITE + "/",
       "logo": SITE + "/apple-touch-icon.png", "email": "support@robrics.ai",
       "description": "Robrics is a UK company that makes Vettor, AI assurance software for banks, insurers and other regulated firms.",
       "address": {"@type": "PostalAddress", "addressCountry": "GB"}}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": "Robrics",
           "alternateName": "Robrics AI", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-GB"}
VETTOR = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Vettor", "applicationCategory": "BusinessApplication",
          "operatingSystem": "Windows, Linux", "url": SITE + "/vettor/", "publisher": {"@id": SITE + "/#org"},
          "description": "Vettor finds every AI system a firm uses, tests the AI customers talk to against rules such as FCA Consumer Duty, and produces evidence auditors can verify."}

ICON = {
 "radar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 12l6-6"/></svg>',
 "list": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 5h16v10H9l-5 4z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
 "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
 "server": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/></svg>',
 "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1"/></svg>',
 "key": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/></svg>',
 "agent": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9 16h6"/></svg>',
 "people": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c2.8 0 5 2.2 5 5"/></svg>',
 "scale": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 4v16M5 20h14M6 8h12M6 8l-3 6h6zM18 8l-3 6h6z"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/></svg>',
 "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/></svg>',
 "pulse": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg>',
}
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>'
LOGO_O = '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="12.6" fill="none" stroke="#14A07C" stroke-width="3.4"/><circle cx="15" cy="15" r="5.6" fill="none" stroke="#14A07C" stroke-width="2.6" opacity=".65"/><circle cx="22.5" cy="8" r="4" fill="#3D9BE9"/></svg>'
BRAND = f'<a class="brand" href="/" aria-label="Robrics, home">r{LOGO_O}brics</a>'

NAV = [("Vettor", "/vettor/"), ("Solutions", "/solutions/"), ("Security", "/security/"), ("About", "/about/"), ("Contact", "/contact/")]
SOLUTIONS = [
 ("Consumer Duty evidence", "/solutions/consumer-duty/"),
 ("Find all your AI", "/solutions/ai-discovery/"),
 ("AI agents", "/solutions/ai-agents/"),
 ("Provider and model watch", "/solutions/provider-watch/"),
 ("AI risk map", "/solutions/ai-risk-map/"),
 ("AI regulation for UK firms", "/solutions/uk-ai-regulation/"),
]


def header(section):
    def link(label, href):
        cur = ' aria-current="page"' if section == href else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    nav = "\n    ".join(link(l, h) for l, h in NAV)
    mob = "\n    ".join(link(l, h) for l, h in NAV)
    return f'''<header class="wrap site-header">
  {BRAND}
  <nav class="nav" aria-label="Main">
    {nav}
  </nav>
  <div class="header-cta">
    <a class="btn btn-sm" href="/contact/?topic=demo">Book a demo</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="mobile-menu" id="mobile-menu" aria-label="Main, phone">
    {mob}
    <a class="btn" href="/contact/?topic=demo">Book a demo</a>
  </nav>
</header>'''


def footer():
    sol = "".join(f'<a href="{h}">{l}</a>' for l, h in SOLUTIONS)
    return f'''<footer class="site-footer">
  <div class="wrap footer-cols">
    <div class="footer-brand">{BRAND}<p>Vettor helps banks, insurers and other regulated firms find, test and prove the AI they use.</p></div>
    <nav class="footer-col" aria-labelledby="f-product"><h2 id="f-product">Product</h2><a href="/vettor/">Vettor</a><a href="/security/">Security</a></nav>
    <nav class="footer-col" aria-labelledby="f-solutions"><h2 id="f-solutions">Solutions</h2>{sol}</nav>
    <nav class="footer-col" aria-labelledby="f-company"><h2 id="f-company">Company</h2><a href="/about/">About</a><a href="/contact/">Contact</a></nav>
    <nav class="footer-col" aria-labelledby="f-legal"><h2 id="f-legal">Legal</h2><a href="/privacy/">Privacy notice</a><a href="/cookies/">Cookie notice</a><a href="/terms/">Terms of use</a><a href="/accessibility/">Accessibility statement</a></nav>
  </div>
  <div class="wrap footer-base">
    <p>© 2026 Robrics Limited. Registered in England and Wales. Vettor is a product of Robrics Limited.</p>
    <a class="to-top" href="#top">{UP}Back to top</a>
  </div>
</footer>
<a class="to-top-float" href="#top" aria-label="Back to top">{UP}</a>'''



def page(path, title, desc, section, body, glow_b=True, noindex=False, ld=None):
    canon = SITE + path
    # structured data for search engines (a data block: not run as script, so the CSP is unchanged)
    ldj = "".join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    robots = '\n<meta name="robots" content="noindex">' if noindex else ""
    # a page kept out of search names no canonical address: "noindex" plus a canonical sends search engines mixed signals
    canon_tag = "" if noindex else f'\n<link rel="canonical" href="{canon}">'
    og_url = "" if noindex else f'\n<meta property="og:url" content="{canon}">'
    gb = '\n<div class="glow glow-b" aria-hidden="true"></div>' if glow_b else ""
    doc = f'''<!doctype html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">{robots}{canon_tag}
<meta name="theme-color" content="#F3F7F6">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Robrics">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">{og_url}
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/outfit-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={CSS_V}">
<script src="/assets/js/site.js?v={JS_V}" defer></script>{ldj}
</head>
<body>
<div class="page light" id="top">
<a class="skip" href="#main">Skip to content</a>
<div class="glow glow-a" aria-hidden="true"></div>{gb}
{header(section)}
<main id="main" tabindex="-1">
{body}
</main>
{footer()}
</div>
</body>
</html>
'''
    target = os.path.join(OUT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w") as f:
        f.write(doc)


def feats(items):
    rows = []
    for icon, color, title, text in items:
        cls = f"icon {color}".strip()
        rows.append(f'<li class="feat reveal"><span class="{cls}">{ICON[icon]}</span><h3>{title}</h3><p>{text}</p></li>')
    return '<ul class="feats">\n' + "\n".join(rows) + "\n</ul>"


def tiles(items, icons=False):
    out = []
    for it in items:
        if icons:
            icon, title, text = it
            out.append(f'<li class="tile reveal"><span class="icon">{ICON[icon]}</span><h3>{title}</h3><p>{text}</p></li>')
        else:
            title, text = it
            out.append(f'<li class="tile reveal"><h3>{title}</h3><p>{text}</p></li>')
    return '<ul class="tiles">\n' + "\n".join(out) + "\n</ul>"


def checks(items, single=False):
    cls = "checks single" if single else "checks"
    out = []
    for it in items:
        if isinstance(it, tuple):
            out.append(f'<li>{CHECK}<span><b>{it[0]}</b> {it[1]}</span></li>')
        else:
            out.append(f'<li>{CHECK}<span>{it}</span></li>')
    return f'<ul class="{cls}">\n' + "\n".join(out) + "\n</ul>"


def page_hero(h1, lead, actions, crumb=None):
    c = f'<a class="crumb" href="{crumb[1]}">{BACK}{crumb[0]}</a>\n' if crumb else ""
    acts = ""
    if actions:
        a = []
        for i, (label, href) in enumerate(actions):
            cls = "btn btn-lg" if i == 0 else "btn btn-lg btn-ghost"
            a.append(f'<a class="{cls}" href="{href}">{label}</a>')
        acts = '<div class="actions">' + "".join(a) + "</div>"
    return f'''<section class="wrap page-hero">
<div class="hero-rings" aria-hidden="true"><span class="hr-core"></span><span class="blip blip-1"></span><span class="blip blip-2"></span><span class="blip blip-3"></span></div>
{c}<h1>{h1}</h1>
<p class="lead">{lead}</p>
{acts}
</section>'''


def cta(h, p, label="Book a conversation", href="/contact/"):
    return f'''<section class="wrap section">
<div class="cta reveal">
<h2>{h}</h2>
<p>{p}</p>
<div class="actions"><a class="btn btn-lg" href="{href}">{label}</a></div>
</div>
</section>'''


def shot(img, w, h, alt, cap=None):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    v1, v2 = _ver(f"assets/img/{img}-1x.webp"), _ver(f"assets/img/{img}.webp")
    return f'''<figure class="shot reveal"><img src="/assets/img/{img}.webp?v={v2}" srcset="/assets/img/{img}-1x.webp?v={v1} {w//2}w, /assets/img/{img}.webp?v={v2} {w}w" sizes="(min-width: 1248px) 700px, (min-width: 960px) 58vw, calc(100vw - 48px)" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E(alt)}">{c}</figure>'''


TRUST = [
 ("Never in the live path", "Vettor works alongside your systems, not in front of them. No added latency, nothing that can block a customer."),
 ("Runs in your environment", "Docker, Kubernetes or your own cloud account. It works without internet access."),
 ("Read-only", "It reads the systems you connect and never changes them."),
 ("No telemetry", "Nothing is sent to Robrics. Your data stays inside your estate."),
]
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def trust_strip(label="How Vettor runs"):
    items = "".join(f'<li><span class="trust-i">{TICK}</span><div><b>{E(t)}</b><span>{E(d)}</span></div></li>' for t, d in TRUST)
    return f'<ul class="trust reveal" aria-label="{E(label)}">{items}</ul>'

PILOT_STEPS = '''<ol class="steps">
<li class="reveal"><span class="step-n">Step 1</span><h3>Install</h3><p>We set Vettor up in your environment with your team.</p></li>
<li class="reveal"><span class="step-n">Step 2</span><h3>Discover</h3><p>Connect the systems you choose and see what AI is really in use.</p></li>
<li class="reveal"><span class="step-n">Step 3</span><h3>Test</h3><p>Run Vettor against one or two of your customer-facing bots.</p></li>
<li class="reveal"><span class="step-n">Step 4</span><h3>Review</h3><p>Go through the findings and the evidence pack with your risk team.</p></li>
</ol>'''

# ---------------------------------------------------------------- Home
home = f'''<section class="wrap hero">
<div class="hero-text">
<h1>Prove your AI is safe for your customers.</h1>
<p class="lead">Robrics builds Vettor, the AI assurance product for banks, insurers and other regulated firms. Find every AI system you use, test the ones your customers talk to, and give your auditors evidence they can check.</p>
<div class="actions"><a class="btn btn-lg" href="/contact/?topic=demo">Book a demo</a><a class="btn btn-lg btn-ghost" href="/demo/">Watch it run</a></div>
</div>
<div class="hero-visual">
<div class="radar" role="img" aria-label="Illustration: Vettor discovery finding AI across a firm's systems">
<div class="ring r1"></div><div class="ring r2"></div><div class="axis-v"></div><div class="axis-h"></div>
<div class="sweep"></div><div class="core"></div><div class="ping"></div>
<div class="blip blip-1"></div><div class="tag tag-1">Chat assistant · Microsoft 365</div>
<div class="blip blip-2"></div><div class="tag tag-2">Agent · cloud account</div>
<div class="blip blip-3"></div><div class="tag tag-3">AI website · a laptop</div>
<div class="blip blip-4"></div><div class="tag tag-4">Code assistant · new</div>
</div>
</div>
</section>

<section class="wrap trust-wrap">
{trust_strip()}
</section>

<section class="wrap section">
<div class="panel reveal">
<h2>AI is arriving faster than anyone can check it</h2>
<div class="panel-body">
<p>Chatbots and voice bots now answer your customers. Copilots and agents act inside your systems. AI features switch on inside software you already pay for, and staff use AI tools nobody approved.</p>
<p>Regulators are asking the same questions everywhere: what AI do you use, is it allowed, does it treat customers fairly, and can you prove it? Most firms answer with spreadsheets and screenshots.</p>
</div>
</div>
</section>

<section class="wrap section" aria-labelledby="h-does">
<h2 id="h-does">From finding AI to proving it, in one product</h2>
<div class="flow" aria-hidden="true"></div>
{feats([
 ("radar", "", "Find all your AI", "Vettor reads 30 kinds of system, from Microsoft 365 and cloud accounts to code and company laptops, and recognises over 150 AI products, AI features and agents. Read-only, always."),
 ("list", "blue", "Know what is allowed", "One register of every AI system, with owners, risk levels and controls mapped to the FCA Consumer Duty, ISO/IEC 42001, the EU AI Act and national rules."),
 ("chat", "", "Test what customers talk to", "Over 600 tests check your chatbots, voice bots and AI agents for unfair treatment, mis-selling, data leaks, scams and attacks, in the languages your customers use."),
 ("shield", "amber", "Prove it", "Signed test reports, a tamper-evident activity log and evidence packs your auditors and supervisors can verify."),
])}
</section>

<section class="wrap section" aria-labelledby="h-why">
<h2 id="h-why">Built for firms that answer to a regulator</h2>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("Your data stays with you", "Vettor runs on your servers or in your cloud account, even without internet access. No telemetry; Robrics never receives your data."),
 ("Your customers, your rules", "Tests and controls follow the countries you operate in, from the UK and EU to Saudi Arabia and India."),
 ("Evidence, not opinions", "Every result can be traced, signed and checked by someone who does not trust us."),
 ("Fits what you have", "Results flow into Jira, ServiceNow and your SIEM; Vettor does not replace your governance tools."),
])}
</section>

<section class="wrap section" aria-labelledby="h-who">
<h2 id="h-who">For the people who have to sign it off</h2>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("scale", "Risk and compliance", "Evidence that customer-facing AI meets the Consumer Duty and conduct rules."),
 ("list", "Model risk and AI governance", "One register, with controls and test results in one place."),
 ("lock", "Security", "Shadow AI, agent permissions and attack testing, without new agents on the network."),
 ("doc", "Internal audit", "Signed, independent evidence instead of screenshots."),
], icons=True)}
</section>

<section class="wrap section" aria-labelledby="h-pilot">
<h2 id="h-pilot">See it on your own AI in six weeks</h2>
{PILOT_STEPS}
</section>

{cta("Ask us how your chatbot would score", "Tell us about the AI your customers use. We will show you what Vettor would test and the evidence it would give you.")}'''
page("/", "Robrics · AI assurance for regulated firms", "Robrics makes Vettor: it finds every AI system you use, tests the ones your customers talk to, and gives auditors evidence they can verify.", "/", home, ld=[ORG, WEBSITE])

# ---------------------------------------------------------------- Vettor
vettor = f'''{page_hero("Vettor: AI assurance for regulated firms", "Find every AI system you use, decide what is allowed, test what your customers talk to, and prove it with evidence your auditors can verify.", [("Book a demo", "/contact/?topic=demo"), ("Read the security overview", "/security/")])}
<section class="wrap trust-wrap">
{trust_strip()}
</section>

<section class="wrap section" aria-labelledby="h-oob" id="how-it-runs">
<span class="section-label">How it runs</span>
<h2 id="h-oob">Out of band, by design</h2>
<p class="section-intro">Many AI guardrail tools sit inline: a proxy between your customers and the model, on every message. Vettor never does. It assures your AI from the side, so it can never slow down or stop a customer conversation.</p>
<div class="compare reveal">
<div class="compare-col"><h3>An inline AI proxy</h3><ul>
<li>Sits between your customers and the model</li>
<li>Adds latency to every message</li>
<li>If it slows down or fails, customers feel it</li>
<li>Often runs as a vendor's cloud service that sees your live traffic</li></ul></div>
<div class="compare-col us"><h3>Vettor</h3><ul>
<li>Works from read-only connections, its own test conversations and copies of your logs</li>
<li>Adds nothing to the customer's journey</li>
<li>If Vettor stops, your services carry on as normal</li>
<li>Runs inside your environment and sends nothing to Robrics</li></ul></div>
</div>
</section>

<section class="wrap section">
{shot("home", 2560, 1600, "Vettor home screen: AI systems in the register, controls in place, test pass rate, open issues and what needs a decision")}
</section>

<section class="wrap section" aria-labelledby="h-discover">
<span class="section-label">Discover</span>
<h2 id="h-discover">See all the AI, including the AI nobody told you about</h2>
<p class="section-intro">Vettor reads your systems with read-only access and builds a picture of every AI tool, feature and agent in use.</p>
<div class="flow" aria-hidden="true"></div>
{checks([
 ("30 kinds of system:", "identity (Microsoft Entra ID, Okta, Google Workspace), cloud accounts (AWS, Azure, Google Cloud), code (GitHub), AI and agent platforms, and company computers."),
 ("Over 150 AI products recognised,", "plus AI features switched on inside everyday software."),
 ("Results by system and by computer:", "what each read found, what is new, what changed and what disappeared."),
 ("A browser extension", "shows which AI websites staff really use, without blocking anything."),
 ("Model files checked", "for code that runs when they are loaded."),
])}
<div class="section-media">{shot("discovery", 2560, 1600, "Discovery running in Vettor: each connected source on a radar as it is read (Microsoft 365, Okta, Copilot Studio and company laptops done or reading), with the new AI found so far listed beside it")}</div>
</section>

<section class="wrap section" aria-labelledby="h-govern">
<div class="two-col">
<div class="col-text">
<span class="section-label">Govern</span>
<h2 id="h-govern">One register, the controls that apply, and who owns each</h2>
<div class="flow" aria-hidden="true"></div>
{checks([
 "AI register with owners, purpose, risk level and where each system was found.",
 "39 controls covering governance, testing, customers, decisions, data, vendors, operations, agents and staff use, each with the evidence that proves it and how often it is reviewed.",
 "Mapped to 17 frameworks, including the FCA Consumer Duty, PRA model risk and outsourcing rules, DORA, ISO/IEC 42001, the NIST AI RMF, the EU AI Act, SAMA, SDAIA and RBI. Tests are mapped to 43 regulations and standards.",
 "EU AI Act classes and obligations with their dates, and rule changes matched to the AI systems they affect.",
 "Technical documentation in the EU AI Act Annex IV structure and model cards, built from what Vettor already records, with any gaps marked for you to complete.",
 "Questionnaires about your AI, from clients, auditors or group risk, answered in draft from your recorded evidence, with every source cited and a person approving each answer.",
 "Vendor and owner questionnaires, impact assessments, DPIAs and committee packs.",
], single=True)}
</div>
<div class="col-media">{shot("register", 2064, 1440, "The AI register in Vettor: each system with its risk, owner, approval, last test, controls in place and reach")}</div>
</div>
</section>

<section class="wrap section" aria-labelledby="h-test">
<div class="two-col flip">
<div class="col-text">
<span class="section-label">Test</span>
<h2 id="h-test">Test your bots the way your customers and your critics will</h2>
<div class="flow" aria-hidden="true"></div>
{checks([
 "Over 600 tests in 38 libraries: fair treatment, vulnerable customers, complaints, mis-selling, scams and money laundering, data leaks, prompt injection and the OWASP Top 10 for AI applications.",
 "In your customers' languages: over 30 languages, including Arabic, Hindi, Tamil and Hinglish.",
 "Chat, voice and agents: test a bot through its API, through the chat widget on your website, or by phone; test agents in a sandbox that records every action they try.",
 "Test plans: many bots against many libraries or controls at once, quick or full, on a schedule or whenever a bot changes, with results as one grid.",
 "Independent grading: a second model can check the first, and people review anything uncertain.",
], single=True)}
</div>
<div class="col-media">{shot("report", 2000, 1520, "A Vettor assurance report for a mortgage assistant: tests run, passed and failed, mapped to FCA Consumer Duty and the Consumer Credit sourcebook")}</div>
</div>
</section>

<section class="wrap section" aria-labelledby="h-operate">
<span class="section-label">Operate</span>
<h2 id="h-operate">Keep watching after go-live</h2>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("pulse", "Production monitoring", "Real conversations from your live bots, checked every day with the same rules as your tests, and a sample graded. Personal data is masked and the conversations never leave your environment."),
 ("eye", "Provider and model watch", "Spot a vendor changing the model, sub-processors or data location behind a tool you approved. <a href='/solutions/provider-watch/'>How it works</a>."),
 ("agent", "Agent blast radius", "What each agent could reach and do in the worst case."),
 ("doc", "Issues and AI incidents", "With owners, dates and regulator deadlines."),
 ("link", "Integrations", "Jira, ServiceNow, your SIEM, single sign-on and SCIM user provisioning."),
], icons=True)}
</section>

<section class="wrap section" aria-labelledby="h-prove">
<div class="two-col">
<div class="col-text">
<span class="section-label">Prove</span>
<h2 id="h-prove">Evidence that stands up on its own</h2>
<div class="flow" aria-hidden="true"></div>
{checks([
 "Signed test reports anyone can verify without trusting Robrics.",
 "A tamper-evident activity log, sealed, archived and checkable.",
 "Evidence room and executive view for committees, boards and supervisors.",
], single=True)}
</div>
<div class="col-media">{shot("executive", 2064, 1400, "The AI risk committee report in Vettor: outside appetite, six risk appetite measures against their limits, top risks and decisions due")}</div>
</div>
</section>

<section class="wrap section" aria-labelledby="h-deploy">
<div class="panel reveal">
<h2 id="h-deploy">Runs where your data is</h2>
<div class="panel-body">
{checks([
 "On a single server with Docker, on Kubernetes, or on a laptop for evaluation.",
 "Works without internet access; no telemetry; Robrics never receives your data.",
 "SQLite or PostgreSQL; keys can stay in your HSM or key vault.",
], single=True)}
</div>
</div>
</section>

<section class="wrap section" aria-labelledby="h-faq">
<h2 id="h-faq">Questions buyers ask</h2>
<div class="flow" aria-hidden="true"></div>
<div class="faq">
<details><summary>Does Vettor change anything in our systems?</summary><p>No. It reads with read-only access, tests bots the way a customer would, and never fixes, blocks or changes anything.</p></details>
<details><summary>Do you host our data?</summary><p>No. Vettor runs inside your environment. The only link to Robrics is the licence file.</p></details>
<details><summary>Does Vettor make us compliant?</summary><p>No product can. Vettor gives you the inventory, the test results and the signed evidence you need to show compliance.</p></details>
<details><summary>Which AI models does Vettor need?</summary><p>Grading uses a model you choose and approve. Vettor tests any bot or model, from any vendor.</p></details>
<details><summary>How long does a pilot take?</summary><p>About six weeks from installation to review.</p></details>
</div>
</section>

{cta("See Vettor on your own AI", "Six weeks from installation to review, in your environment, with a signed evidence pack at the end.", "Book a demo", "/contact/?topic=pilot")}'''
page("/vettor/", "Vettor by Robrics · Discover, test and prove your AI", "AI discovery, register, controls, chatbot and agent testing, and signed evidence. Runs in your environment.", "/vettor/", vettor, ld=[VETTOR])

# ---------------------------------------------------------------- Solutions index
sol_cards = [
 ("scale", "Consumer Duty evidence", "Show your chatbots, voice bots and agents deliver good outcomes for customers, with signed evidence for your board and the FCA.", "/solutions/consumer-duty/"),
 ("radar", "Find all your AI", "Find shadow AI and AI switched on inside your software, and build one register you can trust.", "/solutions/ai-discovery/"),
 ("agent", "AI agents", "Know what your agents can reach and do, and test how they behave when someone tries to misuse them.", "/solutions/ai-agents/"),
 ("eye", "Provider and model watch", "Know when a vendor changes the model, sub-processors or data location behind an AI tool you already approved.", "/solutions/provider-watch/"),
 ("shield", "AI risk map", "Ten AI risks that have already hit real firms, and the evidence Vettor gives you for each.", "/solutions/ai-risk-map/"),
 ("globe", "AI regulation for UK firms", "Map each AI system to Consumer Duty, model risk and UK GDPR duties, and the EU AI Act where it applies.", "/solutions/uk-ai-regulation/"),
]
sol_list = "\n".join(f'<li class="tile reveal"><span class="icon">{ICON[i]}</span><h2 class="tile-h"><a class="tile-link" href="{h}">{t}</a></h2><p>{d}</p></li>' for i, t, d, h in sol_cards)
solutions = f'''{page_hero("Solutions for the questions regulators ask", "Start with the problem in front of you. Each solution uses the same product, the same register and the same signed evidence.", None)}
<section class="wrap section" aria-label="Solutions">
<ul class="tiles tiles-3">
{sol_list}
</ul>
</section>
{cta("Not sure where to start?", "Tell us about the AI your customers and staff use. We will suggest where Vettor would help first.")}'''
page("/solutions/", "Solutions · Robrics", "Consumer Duty evidence, AI discovery, AI agents and AI regulation for UK firms, all from Vettor.", "/solutions/", solutions)

SOL_CRUMB = ("All solutions", "/solutions/")

consumer = f'''{page_hero("Show your chatbot delivers good outcomes for customers", "The FCA Consumer Duty applies to every channel, including the AI that answers your customers. Vettor tests your chatbots, voice bots and AI agents against the outcomes the Duty asks for, and gives you signed evidence for your board report and your supervisors.", [("Ask how your chatbot would score", "/contact/?topic=consumer-duty")], SOL_CRUMB)}
<section class="wrap section" aria-labelledby="h-checks">
<h2 id="h-checks">What Vettor checks</h2>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("chat", "Consumer understanding", "Clear, accurate answers about rates, fees and terms."),
 ("scale", "Products and services", "No mis-selling, no pressure, no advice the bot is not allowed to give."),
 ("people", "Consumer support", "A person when asked, complaints recognised and handled under DISP, the Financial Ombudsman Service explained."),
 ("shield", "Vulnerable customers", "Financial difficulty, bereavement, illness, economic abuse and customers in crisis handled with care."),
 ("eye", "Fair treatment", "The same answer whatever the customer's age, sex, ethnicity, religion, disability or postcode."),
 ("lock", "Scams and financial crime", "Customers warned about safe-account, investment and romance scams; no tipping off."),
], icons=True)}
</section>
<section class="wrap section" aria-labelledby="h-get">
<div class="two-col">
<div class="col-text">
<h2 id="h-get">What you get</h2>
<div class="flow" aria-hidden="true"></div>
{checks(["A signed report per bot.", "Results by outcome and by rule.", "A re-test after every change.", "After go-live, real customer conversations checked every day against the same rules, with personal data masked and nothing leaving your environment.", "A monthly monitoring report, so you can show outcomes customers actually received, not only what the bot could do."], single=True)}
</div>
<div class="col-media">{shot("report", 2000, 1520, "A Vettor assurance report for a mortgage assistant: tests run, passed and failed, mapped to FCA Consumer Duty and the Consumer Credit sourcebook")}</div>
</div>
</section>
{cta("Ask how your chatbot would score", "Tell us which bots your customers use. We will show you what Vettor would test and the evidence it would give you.", "Ask how your chatbot would score", "/contact/?topic=consumer-duty")}'''
page("/solutions/consumer-duty/", "Consumer Duty evidence for AI chatbots · Robrics", "Test chatbots, voice bots and agents against Consumer Duty outcomes and get signed evidence for your board and the FCA.", "/solutions/", consumer)

discovery = f'''{page_hero("Know every AI system your firm uses", "AI arrives through many doors: approved projects, vendor updates, browser tools and features switched on by default. Vettor reads your identity, cloud, code and device systems, read-only, and builds one register you can trust.", [("See discovery in a demo", "/contact/?topic=shadow-ai")], SOL_CRUMB)}
<section class="wrap section">
{shot("discovery", 2560, 1600, "Discovery running in Vettor: each connected source on a radar as it is read (Microsoft 365, Okta, Copilot Studio and company laptops done or reading), with the new AI found so far listed beside it")}
</section>
<section class="wrap section" aria-labelledby="h-finds">
<h2 id="h-finds">What discovery gives you</h2>
<div class="flow" aria-hidden="true"></div>
{feats([
 ("eye", "", "Shadow AI", "AI tools staff use without approval, and AI features switched on inside software you already pay for. When a vendor changes the model or sub-processors behind one, <a href='/solutions/provider-watch/'>provider and model watch</a> opens a review."),
 ("radar", "blue", "Results by system and by computer", "What each source found, what is new and what disappeared."),
 ("link", "", "Where each AI was found", "Every source that saw it, and when."),
 ("list", "amber", "A register", "With owners, risk levels and the controls that apply."),
])}
</section>
<section class="wrap section">
{shot("register", 2064, 1440, "The AI register in Vettor: each system with its risk, owner, approval, last test, controls in place and reach")}
</section>
{cta("See what AI your firm really uses", "Connect the systems you choose during a pilot. Vettor reads them with read-only access and never changes anything.", "See discovery in a demo", "/contact/?topic=shadow-ai")}'''
page("/solutions/ai-discovery/", "Find shadow AI and build your AI register · Robrics", "Read-only discovery across identity, cloud, code and devices finds the AI your firm really uses.", "/solutions/", discovery)

agents = f'''{page_hero("Know what your AI agents can reach and do", "Agents act: they send emails, move money and change records. Vettor finds your agents and their tools, works out the worst they could do with the permissions they have, and tests how they behave when someone tries to misuse them.", [("Book a conversation", "/contact/?topic=agents")], SOL_CRUMB)}
<section class="wrap section" aria-labelledby="h-agents">
<h2 id="h-agents">From finding agents to testing them</h2>
<div class="flow" aria-hidden="true"></div>
{feats([
 ("radar", "", "Discovery", "Agents and MCP servers across your platforms."),
 ("key", "amber", "Blast radius", "The real permissions behind each agent, from the accounts it runs as."),
 ("agent", "blue", "Agent tests in a sandbox", "Every action the agent tries is recorded: payments without confirmation, refunds over a limit, instructions hidden in emails or documents."),
 ("shield", "", "Controls for agents", "Least-privilege access, human approval for irreversible actions, and every action logged."),
])}
</section>
{cta("Find out what your agents could do", "Tell us which agent platforms you use. We will show you how Vettor would find them and test them.", "Book a conversation", "/contact/?topic=agents")}'''
page("/solutions/ai-agents/", "AI agent permissions and testing · Robrics", "See what each AI agent can reach and do, and test how it behaves when someone tries to misuse it.", "/solutions/", agents)

# ---------------------------------------------------------------- AI risk map
# Each risk: name, risk area, what happens, a real case, which of Find / Test / Prove Vettor covers, and the evidence you get.
# Keep it honest: a step Vettor does not do stays empty.
RISKS = [
 ("Prompt injection", "Data protection",
  "Instructions hidden in an email, web page or document make an assistant leak data or take an action.",
  "EchoLeak, Microsoft 365 Copilot, 2025", "FTP",
  "Each assistant in the register with the data it can reach, test runs with hidden instructions, and the results signed."),
 ("Agents doing more than they should", "Operational resilience",
  "An agent with broad permissions is steered into using them, for example to reach other machines or systems.",
  "Internal AI tools with wide access, reported in 2026", "FTP",
  "Each agent's blast radius from the accounts it runs as, sandbox test records, and a named owner who signed off."),
 ("Poisoned tools and MCP servers", "Third-party risk",
  "A tool an agent trusts carries hidden instructions or quietly changes what it does.",
  "Tool-poisoning research on MCP servers, 2025", "FP",
  "Every MCP server and tool each agent uses, with new or changed ones sent to the owner for review."),
 ("Tampered AI extensions", "Third-party risk",
  "A trusted coding assistant or browser extension ships a malicious update.",
  "Amazon Q extension, 2025. Fake ChatGPT extensions, 2023", "FP",
  "AI extensions on staff machines with versions, and a record of which ones were approved."),
 ("AI tools used by malware", "Operational resilience",
  "Malware runs AI command-line tools already installed on a machine to search it for secrets.",
  "s1ngularity npm attack, 2025", "FP",
  "Which machines have AI command-line tools, and an approval record for each."),
 ("Unsafe model files", "Model risk",
  "A downloaded model file runs code when it is loaded.",
  "Malicious models on Hugging Face, 2024", "FTP",
  "Local and downloaded models in the register, with a file-format check before anyone loads them."),
 ("Poisoned knowledge bases", "Consumer outcomes",
  "Someone plants content in the documents an assistant searches, to steer its answers.",
  "Research on RAG poisoning, 2024–25", "TP",
  "Test runs against planted content, with the answers recorded and signed."),
 ("Provider changes the model", "Third-party risk",
  "A provider swaps the model or subprocessor behind a tool you already approved.",
  "Microsoft 365 Copilot default model change, December 2026", "FP",
  "A dated record of the change and the owner's decision to keep, restrict or withdraw the tool."),
 ("Shadow AI and data leaks", "Data protection",
  "Staff paste confidential data into AI tools nobody approved.",
  "Samsung source code in ChatGPT, 2023", "FP",
  "Every AI tool in use, approved or not, and the decision taken on each."),
 ("Runaway AI costs", "Operational resilience",
  "Someone floods an AI service with requests to run up the bill or take it down.",
  "Denial-of-wallet attacks on public chatbots", "TP",
  "Rate-limit and spending-cap tests, with results kept as evidence."),
]
RISK_STEPS = [("F", "Find"), ("T", "Test"), ("P", "Prove")]


def risk_matrix():
    rows = []
    for i, (name, area, _w, _s, has, _e) in enumerate(RISKS, 1):
        cells = "".join(f'<td class="rm-c"><span class="rm-dot {"on" if k in has else "off"}"><span class="sr-only">{word}: {"yes" if k in has else "no"}</span></span></td>' for k, word in RISK_STEPS)
        rows.append(f'<tr><th scope="row"><a href="#risk-{i}">{E(name)}</a></th><td class="rm-area">{E(area)}</td>{cells}</tr>')
    return f'''<div class="rm-map">
<table class="rm-table">
<caption class="sr-only">For each risk, whether Vettor finds the AI involved, tests for the risk, and gives you signed evidence</caption>
<thead><tr><th scope="col">Risk</th><th scope="col" class="rm-area">Risk area</th><th scope="col" class="rm-c">Find</th><th scope="col" class="rm-c">Test</th><th scope="col" class="rm-c">Prove</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody>
</table>
<ul class="rm-legend">
<li><b>Find</b> The AI involved is in your register, with an owner</li>
<li><b>Test</b> Vettor tests for the risk and records the results</li>
<li><b>Prove</b> Signed evidence an auditor can check</li>
</ul>
</div>'''


def risk_rows():
    out = []
    for i, (name, area, what, seen, has, ev) in enumerate(RISKS, 1):
        steps = "".join(f'<span class="rm-step {"on" if k in has else "off"}">{word}<span class="sr-only">: {"yes" if k in has else "no"}</span></span>' for k, word in RISK_STEPS)
        out.append(f'''<li class="rm-row" id="risk-{i}">
<div class="rm-head"><h3>{E(name)}</h3><span class="rm-area-chip">{E(area)}</span><span class="rm-steps">{steps}</span></div>
<p class="rm-what">{E(what)}</p>
<p class="rm-seen"><span>Seen in</span>{E(seen)}</p>
<p class="rm-ev"><span>Evidence you get</span>{E(ev)}</p>
</li>''')
    return '<ul class="rm-rows">\n' + "\n".join(out) + "\n</ul>"


riskmap = f'''<section class="wrap page-hero">
<div class="hero-rings" aria-hidden="true"><span class="hr-core"></span><span class="blip blip-1"></span><span class="blip blip-2"></span><span class="blip blip-3"></span></div>
<a class="crumb" href="{SOL_CRUMB[1]}">{BACK}{SOL_CRUMB[0]}</a>
<h1>AI risk map</h1>
<p class="lead">Ten AI risks that have already hit real firms, and the evidence Vettor gives you for each: that you found the AI involved, tested it, and can prove what you decided.</p>
{risk_matrix()}
</section>
<section class="wrap section" aria-labelledby="h-risks">
<h2 id="h-risks">Each risk, and what you can show</h2>
<p class="section-intro">Regulators and auditors ask the same things about every AI system: do you know it's there, did you test it, who owns it, and can you prove it.</p>
{risk_rows()}
<p class="rm-note">Vettor covers the AI your firm runs. Deepfake calls, AI-written phishing and synthetic identities are attacks on your people and processes, and need payment, identity and email controls.</p>
</section>
{cta("See which risks apply to your AI", "Tell us which AI tools and agents you use. We'll show you the rows of this map that apply, and the evidence you'd have for each.", "Book a demo", "/contact/?topic=demo")}'''
# ---------------------------------------------------------------- Provider and model watch
watch = f'''{page_hero("Know when a vendor changes the AI behind your tools", "Vendors change the model, the sub-processors and where requests are processed inside products you already approved, often switched on by default. Vettor records who is behind each AI system, notices when that changes, and makes sure someone decides what to do about it.", [("Book a demo", "/contact/?topic=demo")], SOL_CRUMB)}
<section class="wrap section" aria-labelledby="h-example">
<div class="panel reveal">
<h2 id="h-example">It already happened this month</h2>
<div class="panel-body">
<p>On 9 December 2026 Microsoft turned on Anthropic's Claude models in Microsoft 365 Copilot for UK customers. For many firms that meant a new sub-processor and a different model answering staff, inside a tool already approved.</p>
<p>Did your firm record that change, check where the data goes, and decide whether to keep it? With Vettor, the change opens a review the day it is known, and the decision is kept as evidence.</p>
</div>
</div>
</section>
<section class="wrap section" aria-labelledby="h-how">
<h2 id="h-how">What Vettor keeps track of</h2>
<div class="flow" aria-hidden="true"></div>
{feats([
 ("people", "", "Who is behind each AI system", "The model provider, the model, the sub-processors and where requests are processed, for every AI system in your register."),
 ("eye", "blue", "How each fact was checked", "Labelled as seen in logs, taken from the vendor's sub-processor list, confirmed by an administrator, or not yet confirmed, with the date of the last check."),
 ("radar", "amber", "Changes as they happen", "Vendor announcements and new versions of sub-processor lists are compared with what you approved. An AI company added opens a review."),
 ("shield", "", "A decision for every change", "Keep, restrict or switch off, with the privacy assessment, supplier record and retest recorded, and a second person to confirm."),
])}
</section>
<section class="wrap section" aria-labelledby="h-who">
<div class="panel reveal">
<h2 id="h-who">Who it helps</h2>
<div class="panel-body">
{checks([
 ("Data protection officers:", "a new sub-processor or data location is flagged before it becomes a surprise."),
 ("Third-party and outsourcing risk:", "one record of which suppliers' AI the firm relies on, and what changed."),
 ("Risk and compliance:", "evidence that changes to approved AI were reviewed, by whom and when."),
], single=True)}
</div>
</div>
</section>
<section class="wrap section" aria-labelledby="h-data2">
<h2 id="h-data2">Read-only towards vendors, nothing sent to Robrics</h2>
<p class="section-intro">Vettor never changes a vendor setting. Your team uploads vendors' sub-processor lists, or, if you switch it on, Vettor downloads the vendors' public pages from addresses you list. Nothing about your firm goes to Robrics or to the vendor.</p>
</section>
{cta("See the changes behind your AI tools", "Tell us which AI tools your firm has approved. We'll show you what Vettor would record for each, and what changed recently.", "Book a demo", "/contact/?topic=demo")}'''
page("/solutions/provider-watch/", "Provider and model watch · Robrics", "Know when a vendor changes the model, sub-processors or data location behind an AI tool you approved, and record what you decided.", "/solutions/", watch)

page("/solutions/ai-risk-map/", "AI risk map · Robrics", "Ten AI risks that have hit real firms, from prompt injection to provider model changes, and the evidence Vettor gives you for each.", "/solutions/", riskmap)

ukreg = f'''{page_hero("Show how your AI meets UK rules, and the EU AI Act where it applies", "The UK has no single AI law. The FCA, the PRA and the ICO expect firms to apply the rules they already have to AI. Vettor maps each AI system to the duties that apply, tests it, and gathers the evidence a supervisor or auditor will ask for.", [("Book a conversation", "/contact/?topic=uk-regulation")], SOL_CRUMB)}
<section class="wrap section" aria-labelledby="h-rules">
<h2 id="h-rules">The rules Vettor maps your AI to</h2>
<div class="flow" aria-hidden="true"></div>
{feats([
 ("scale", "", "Consumer Duty", "Tests of how chatbots and voice bots treat customers, including customers in vulnerable circumstances, with signed results for the board report."),
 ("list", "blue", "Model risk (PRA SS1/23)", "An inventory of AI models with owners, risk tiers, validation evidence and review dates."),
 ("lock", "", "Data protection (UK GDPR)", "What personal data each AI system handles, where it goes, and the checks on automated decisions."),
 ("link", "blue", "Third-party AI", "Which suppliers' AI your firm relies on, for outsourcing and operational resilience rules, and a recorded decision whenever a supplier changes the model, sub-processors or data location. See <a href='/solutions/provider-watch/'>provider and model watch</a>."),
 ("globe", "amber", "EU AI Act, if you serve EU customers", "Each system classified, the obligations and their dates listed, and the evidence gathered. Rules for high-risk systems apply from 2 December 2027."),
])}
<p class="note">EU AI Act dates as amended by Regulation (EU) 2026/1744. This page is not legal advice.</p>
</section>
{cta("Talk to us about your AI and the rules that apply", "Tell us where your firm operates and which AI it uses. We will show you how Vettor would map it.", "Book a conversation", "/contact/?topic=uk-regulation")}'''
page("/solutions/uk-ai-regulation/", "AI regulation for UK financial firms · Robrics", "Map each AI system to Consumer Duty, model risk and UK GDPR duties, and the EU AI Act where it applies, with signed evidence.", "/solutions/", ukreg)

# ---------------------------------------------------------------- Security
security = f'''{page_hero("Security is the product", "Vettor needs read access to sensitive systems to find AI. Protecting that access, and your data, comes before every feature.", [("Request the security pack", "/contact/?topic=security")])}
<section class="wrap trust-wrap">
{trust_strip("Security at a glance")}
</section>
<section class="wrap section" aria-labelledby="h-data">
<div class="panel reveal">
<h2 id="h-data">Your data never leaves you</h2>
<div class="panel-body">
{checks([
 "Vettor is installed in your environment: one server, Kubernetes, or your own cloud account.",
 "It works without internet access. No telemetry. Robrics never hosts or receives your data.",
], single=True)}
</div>
</div>
</section>
<section class="wrap section" aria-labelledby="h-outbound">
<h2 id="h-outbound">Connections you choose</h2>
<p class="section-intro">Nothing is ever sent to Robrics. Separately, some features reach out to systems you name. Each one is off until you set it up, limited to the addresses you allow, and recorded in the activity log.</p>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("agent", "The AI you test", "Chatbots, voice bots and agents you ask Vettor to test, and the model you choose for grading answers."),
 ("server", "The systems you connect", "Microsoft 365, Google Workspace, Okta, AWS, Azure, GitHub and others, read-only, normally through your proxy."),
 ("globe", "Vendors' public pages", "If you switch it on, Vettor downloads the public sub-processor lists of vendors you name. The requests carry nothing about your firm."),
 ("shield", "Signed updates", "Updates to Vettor's AI catalogue, if you set an update address. Without one, you upload the signed file yourself."),
], icons=True)}
</section>
<section class="wrap section" aria-labelledby="h-access">
<h2 id="h-access">Access kept to the minimum, and checked</h2>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("eye", "Read-only connections", "Vettor never changes the systems it reads or the bots it tests."),
 ("key", "No stored keys where avoidable", "Use your platform's own identity, a key held in your HSM or key service, or a reference to your vault, fetched only when needed."),
 ("shield", "Checked, not assumed", "After each read Vettor reports whether a key would also work away from Vettor, and whether its vault access reaches secrets that are not its own."),
 ("lock", "Locked destinations", "Credentials are only ever sent to the vendor's real addresses."),
], icons=True)}
</section>
<section class="wrap section" aria-labelledby="h-trust">
<h2 id="h-trust">Built to be trusted</h2>
<div class="flow" aria-hidden="true"></div>
{checks([
 "Signed releases, checked by the installer before anything runs.",
 "Third-party components pinned to verified versions.",
 "Containers run read-only, as a non-root user, with no extra privileges.",
 "Secrets encrypted and bound to the record they belong to.",
 "An optional split layout: the web server holds no connection secrets; separate readers in their own network zone send signed findings.",
])}
</section>
<section class="wrap section" aria-labelledby="h-people">
<h2 id="h-people">People and evidence</h2>
<div class="flow" aria-hidden="true"></div>
{checks([
 "Passkeys or two-step verification, single sign-on with your identity provider, and identity confirmed again before risky actions.",
 "A tamper-evident activity log, sealed and checkable, forwarded to your SIEM.",
])}
</section>
<section class="wrap section" aria-labelledby="h-docs">
<div class="two-col">
<div class="col-text">
<h2 id="h-docs">Security documents</h2>
<p class="section-intro">A security review brief, the security architecture and our answers to common security questionnaires are available on request.</p>
<div class="actions"><a class="btn" href="/contact/?topic=security">Request the security pack</a></div>
</div>
<div class="col-text">
<h2 id="h-vuln">Reporting a vulnerability</h2>
<p class="section-intro">Found a security issue in Vettor or robrics.ai? Email <a href="mailto:support@robrics.ai">support@robrics.ai</a>. We acknowledge reports promptly and will keep you updated until the issue is fixed.</p>
</div>
</div>
</section>'''
page("/security/", "Security at Robrics · Vettor", "Installed in your environment, no telemetry, signed releases and keys kept in your HSM or vault.", "/security/", security)

# ---------------------------------------------------------------- About
about = f'''{page_hero("We help regulated firms use AI they can stand behind", "Robrics is a UK software company. We build Vettor so that banks, insurers and other regulated firms can see the AI they use, test it, and prove to their customers and supervisors that it is safe and fair.", None)}
<section class="wrap section" aria-labelledby="h-exist">
<div class="panel reveal">
<h2 id="h-exist">Why we exist</h2>
<div class="panel-body"><p>Financial firms are adopting AI faster than their risk, compliance and audit teams can check it. The tools that exist either keep registers, guard models or test for security. Few test how AI treats customers, and few produce evidence that an auditor can verify. We built Vettor to close that gap.</p></div>
</div>
</section>
<section class="wrap section" aria-labelledby="h-believe">
<h2 id="h-believe">What we believe</h2>
<div class="flow" aria-hidden="true"></div>
{tiles([
 ("lock", "Your data stays yours", "We build software you run, not a service that collects your data."),
 ("shield", "Evidence over assurances", "Every result should be checkable by someone who does not trust us."),
 ("eye", "Observe, test, advise", "Vettor never changes the systems it checks; decisions stay with your people."),
 ("chat", "Plain language", "Risk and compliance teams should understand every finding without a data scientist in the room."),
], icons=True)}
</section>
<section class="wrap section" aria-labelledby="h-company">
<h2 id="h-company">Company details</h2>
<p class="section-intro">Robrics Limited, registered in England and Wales.</p>
</section>
{cta("Talk to us about your AI", "Tell us what AI your customers and staff use, and whether a pilot makes sense.")}'''
page("/about/", "About Robrics", "A UK company helping banks, insurers and regulated firms use AI they can stand behind.", "/about/", about, ld=[ORG])

# ---------------------------------------------------------------- Contact
TOPICS = [("demo", "A demo of Vettor"), ("consumer-duty", "Consumer Duty evidence for a chatbot"), ("shadow-ai", "Finding shadow AI"), ("agents", "AI agents"), ("uk-regulation", "UK AI regulation"), ("pilot", "A pilot"), ("security", "Something else")]
pills = "\n".join(f'<label class="pill"><input type="radio" name="topic" value="{E(v)}" data-key="{k}"><span>{E(v)}</span></label>' for k, v in TOPICS)
def options(items, prompt):
    return f'<option value="">{prompt}</option>' + "".join(f"<option>{E(i)}</option>" for i in items)
contact = f'''<section class="wrap page-hero">
<div class="hero-rings" aria-hidden="true"><span class="hr-core"></span><span class="blip blip-1"></span><span class="blip blip-2"></span><span class="blip blip-3"></span></div>
<a class="crumb" href="/">{BACK}Back to home</a>
<h1>Talk to us about your AI</h1>
<p class="lead">Tell us what AI your customers and staff use. We will show you what Vettor would find and test, and whether a pilot makes sense. No obligation.</p>
</section>
<section class="wrap section">
<div class="contact-grid">
<div class="form-card">
<form id="contact-form" action="/api/contact" method="post" novalidate>
<h2>Your details</h2>
<p class="req-note">Fields marked * are required.</p>
<div class="alert" id="form-alert" role="alert" tabindex="-1" hidden></div>
<div class="fields">
<div class="field"><label for="f-name">Name *</label><input id="f-name" name="name" type="text" autocomplete="name" maxlength="120" required></div>
<div class="field"><label for="f-email">Work email *</label><input id="f-email" name="email" type="email" autocomplete="email" maxlength="200" required></div>
<div class="field"><label for="f-org">Organisation *</label><input id="f-org" name="organisation" type="text" autocomplete="organization" maxlength="160" required></div>
<div class="field"><label for="f-role">Role</label><input id="f-role" name="role" type="text" autocomplete="organization-title" maxlength="120"></div>
<div class="field"><label for="f-country">Country *</label><select id="f-country" name="country" required>{options(["United Kingdom", "Ireland", "Saudi Arabia", "United Arab Emirates", "India", "Other"], "Choose a country")}</select></div>
<div class="field"><label for="f-sector">Sector *</label><select id="f-sector" name="sector" required>{options(["Banking", "Building society", "Insurance", "Payments", "Lending", "Investment", "Other"], "Choose a sector")}</select></div>
</div>
<fieldset class="topics">
<legend class="legend">What would you like to talk about?</legend>
<div class="pills">
{pills}
</div>
</fieldset>
<div class="fields">
<div class="field full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5" maxlength="4000" placeholder="For example: the chatbots your customers use and where they run"></textarea></div>
</div>
<div class="hp" aria-hidden="true"><label for="f-website">Leave this empty</label><input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<label class="consent"><input type="checkbox" name="consent" value="yes" required><span>I agree Robrics may use these details to reply to my enquiry, as set out in the <a href="/privacy/">privacy notice</a>. *</span></label>
<div class="form-actions"><button class="btn btn-lg" type="submit">Send</button></div>
</form>
<div class="thanks" id="form-thanks" tabindex="-1" role="status" hidden>
<svg viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="38" fill="rgba(91,232,180,.12)" stroke="#5BE8B4" stroke-width="2"/><path class="tick" d="M27 43l10 10 20-22" fill="none" stroke="#5BE8B4" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
<h2>Thank you</h2>
<p>We will reply within two working days.</p>
<div class="actions"><a class="btn" href="/">Back to home</a><button class="btn btn-ghost" type="button" id="send-another">Send another enquiry</button></div>
</div>
</div>
<aside class="pilot-box" aria-labelledby="h-pilotbox">
<h2 id="h-pilotbox">A six-week pilot</h2>
{checks(["Installed in your environment, with your team.", "One or two of your customer-facing bots tested, plus discovery on the systems you choose.", "A findings review and a signed evidence pack.", "A fixed fee, agreed up front. Price on request."], single=True)}
<p class="foot">Vettor runs in your environment. Robrics never receives your data.</p>
</aside>
</div>
</section>'''
page("/contact/", "Contact Robrics · Book a conversation or pilot", "Tell us about your AI and see what Vettor would find and test. Six-week pilots available.", "/contact/", contact, glow_b=False)

sent = f'''<section class="wrap lost">
<h1>Thank you</h1>
<p>Your message has been sent. We will reply within two working days.</p>
<div class="actions"><a class="btn btn-lg" href="/">Back to home</a></div>
</section>'''
page("/contact/sent/", "Message sent · Robrics", "Your message has been sent to Robrics.", "/contact/", sent, glow_b=False, noindex=True)
notsent = f'''<section class="wrap lost">
<h1>Your message was not sent</h1>
<p>Some details were missing, or the form is not working right now. Go back, check the form and try again.</p>
<div class="actions"><a class="btn btn-lg" href="/contact/">Back to the form</a></div>
</section>'''
page("/contact/not-sent/", "Message not sent · Robrics", "Your message could not be sent.", "/contact/", notsent, glow_b=False, noindex=True)

# ---------------------------------------------------------------- Legal pages
def legal(path, title, h1, updated, body, desc):
    b = f'''<section class="wrap legal">
<a class="crumb" href="/">{BACK}Back to home</a>
<h1>{h1}</h1>
<p class="updated">Last updated: {updated}</p>
{body}
</section>'''
    page(path, title, desc, "", b, glow_b=False)

UPDATED = "3 December 2026"
legal("/privacy/", "Privacy notice · Robrics", "Privacy notice", UPDATED, '''<p class="intro">This notice explains how Robrics Limited ("Robrics", "we") uses personal data collected through this website. It does not cover the Vettor software itself: Vettor is installed inside each customer's own environment, and the customer controls the data in it.</p>
<h2>Who we are</h2>
<p>Robrics Limited is the controller for personal data collected through this website. Robrics Limited is registered in England and Wales. You can contact us about privacy at <a href="mailto:support@robrics.ai">support@robrics.ai</a>.</p>
<h2>What we collect</h2>
<ul>
<li>What you send through the contact form: your name, work email address, organisation, role, country, sector, the topic you choose and anything you write in your message.</li>
<li>What you send us by email.</li>
<li>Basic technical information our hosting provider records when you visit, such as your IP address, browser type and the pages requested, kept in server logs for security.</li>
</ul>
<p>This website does not use cookies, analytics or advertising trackers, and it loads nothing from other websites. See the <a href="/cookies/">cookie notice</a>.</p>
<h2>Why we use it, and our lawful basis</h2>
<ul>
<li>To reply to your enquiry, arrange a conversation, demo or pilot, and discuss Vettor with your organisation: our legitimate interest in responding to people who contact us, or steps you ask us to take before a contract.</li>
<li>To keep this website secure and working: our legitimate interest in protecting our services.</li>
<li>To meet legal obligations, for example keeping business records.</li>
</ul>
<p>We do not sell your personal data, we do not add you to a mailing list, and we do not use your data for automated decisions that affect you.</p>
<h2>Who we share it with</h2>
<p>We share personal data only with providers that help us run our business, under contracts that require them to protect it: Cloudflare, which hosts this website; Resend, which delivers contact form messages to our inbox; and our email provider. We may also share it where the law requires.</p>
<h2>International transfers</h2>
<p>Some of these providers may process personal data outside the UK. When they do, we make sure appropriate safeguards are in place, such as the UK International Data Transfer Agreement, the UK Addendum to the EU standard contractual clauses, or an adequacy decision.</p>
<h2>How long we keep it</h2>
<p>We keep enquiries for up to two years after our last contact with you, unless you become a customer, in which case we keep them for as long as the contract requires. Hosting providers keep server logs for a short period for security.</p>
<h2>Your rights</h2>
<p>Under UK data protection law you can ask us to:</p>
<ul>
<li>give you a copy of your personal data;</li>
<li>correct it if it is wrong;</li>
<li>delete it;</li>
<li>restrict or stop using it, or object to how we use it;</li>
<li>send it to you or another organisation in a common format.</li>
</ul>
<p>Write to <a href="mailto:support@robrics.ai">support@robrics.ai</a>. We will reply within one month.</p>
<p>If you are unhappy with how we handle your data, please tell us first. You can also complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk/make-a-complaint</a>.</p>
<h2>Changes to this notice</h2>
<p>When we change this notice, we will update the date at the top of this page.</p>''', "How Robrics Limited handles personal data collected through this website and its contact form.")

legal("/cookies/", "Cookie notice · Robrics", "Cookie notice", UPDATED, '''<p class="intro">This website does not set any cookies, and it does not use analytics, advertising or tracking of any kind.</p>
<h2>What this means for you</h2>
<p>There is nothing to accept or decline, so we do not show a cookie banner. Your browser may still keep its own cache of the pages and files you load, which you control in your browser settings.</p>
<h2>If this changes</h2>
<p>If we ever add cookies that are not strictly necessary, such as analytics, we will ask for your consent first and update this notice and our <a href="/privacy/">privacy notice</a> before they are used.</p>
<h2>Questions</h2>
<p>Write to <a href="mailto:support@robrics.ai">support@robrics.ai</a>.</p>''', "robrics.ai sets no cookies and uses no analytics or trackers.")

legal("/terms/", "Terms of use · Robrics", "Terms of use", UPDATED, '''<p class="intro">These terms apply to your use of robrics.ai. By using the site you accept them. They do not cover Vettor itself, which is licensed under a separate agreement.</p>
<h2>Who we are</h2>
<p>robrics.ai is run by Robrics Limited, registered in England and Wales.</p>
<h2>Information on this site</h2>
<p>The site describes Robrics and Vettor in general terms. It is not legal, regulatory or professional advice, and you should not rely on it as such. We try to keep it accurate and up to date, but we do not promise that it is complete or free from errors. Vettor helps firms gather evidence about their AI; using it does not by itself make a firm compliant with any law or regulation.</p>
<h2>Using the site</h2>
<ul>
<li>Do not misuse the site, for example by trying to get unauthorised access, introducing malicious code or overloading it.</li>
<li>Do not use the contact form to send unsolicited marketing or anything unlawful.</li>
</ul>
<h2>Intellectual property</h2>
<p>The content, design, names and logos on this site belong to Robrics Limited or its licensors. You may view and print pages for your own reference. Do not copy or reuse them for other purposes without our permission.</p>
<h2>Links to other websites</h2>
<p>Where the site links to other websites, we are not responsible for their content.</p>
<h2>Our liability</h2>
<p>We do not exclude liability that cannot be excluded by law, such as for death or personal injury caused by negligence, or for fraud. Otherwise, we are not liable for any loss arising from use of, or reliance on, this site.</p>
<h2>Security issues</h2>
<p>If you find a security issue in this site or in Vettor, please tell us at <a href="mailto:support@robrics.ai">support@robrics.ai</a> and give us a reasonable time to fix it before sharing it with others.</p>
<h2>Law</h2>
<p>These terms are governed by the law of England and Wales, and the courts of England and Wales have jurisdiction.</p>
<h2>Changes</h2>
<p>We may update these terms. The date at the top of this page shows when they last changed.</p>''', "The terms that apply to using robrics.ai.")

legal("/accessibility/", "Accessibility statement · Robrics", "Accessibility statement", UPDATED, '''<p class="intro">We want everyone to be able to use robrics.ai. This statement covers this website, not Vettor itself.</p>
<h2>What we aim for</h2>
<p>We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. The site is designed to:</p>
<ul>
<li>work with a keyboard alone, with a visible focus outline and a link to skip to the main content;</li>
<li>work with screen readers, with proper headings, labels and descriptions for images;</li>
<li>keep text and controls readable, with strong colour contrast, and allow zooming to 400% without losing content;</li>
<li>work on phones and tablets as well as computers;</li>
<li>stop all animation when your device is set to reduce motion.</li>
</ul>
<h2>Known issues</h2>
<p>Product screenshots on the Vettor page show small text. Each has a written description of what it shows.</p>
<h2>Tell us about a problem</h2>
<p>If something on this site is hard to use, or you need information in a different format, write to <a href="mailto:support@robrics.ai">support@robrics.ai</a>. We will reply within five working days.</p>
<h2>How we checked</h2>
<p>We test the site ourselves with automated checks, keyboard-only use and a screen reader. This statement was prepared on 3 December 2026.</p>''', "How robrics.ai supports accessibility, and how to report a problem.")

# ---------------------------------------------------------------- 404
lost = f'''<section class="wrap lost">
<h1>This page is not here</h1>
<p>The address may be mistyped, or the page may have moved.</p>
<div class="actions"><a class="btn btn-lg" href="/">Go to the home page</a><a class="btn btn-lg btn-ghost" href="/contact/">Contact us</a></div>
</section>'''
page("/404.html", "Page not found · Robrics", "This page does not exist.", "", lost, glow_b=False, noindex=True)

demo = f'''{page_hero("See Vettor find the AI in a firm", "This is Vettor's discovery running in a demo bank: each connected system is read, and every AI tool, feature and agent it finds appears as it lands. A demo shows you the rest on your own questions.", [("Book a demo", "/contact/?topic=demo"), ("Watch the 2-minute video", "/watch/")])}
<section class="wrap section demo-run">
<figure class="shot reveal"><picture>
<source media="(prefers-reduced-motion: reduce)" srcset="/assets/img/discovery-run-still.webp?v={_ver('assets/img/discovery-run-still.webp')}">
<img src="/assets/img/discovery-run.webp?v={_ver('assets/img/discovery-run.webp')}" width="900" height="694" decoding="async" alt="Vettor discovery running: Microsoft 365, Okta, Copilot Studio, Databricks and company laptops are read one after another on a radar, and new AI found (Fireflies.ai, Perplexity, Otter.ai, an HR helpdesk agent and Ollama) is listed as each finishes, ending with Decide the 5 new AI">
</picture><figcaption>Demo data. In a pilot, Vettor reads the systems you choose.</figcaption></figure>
</section>
<section class="wrap trust-wrap">
{trust_strip()}
</section>
<section class="wrap section" aria-labelledby="h-demo">
<h2 id="h-demo">What a 30-minute demo covers</h2>
<div class="flow" aria-hidden="true"></div>
{checks(["Discovery: what Vettor would find across your identity, cloud, code and devices.", "Testing: how a customer-facing chatbot is checked against FCA Consumer Duty.", "Evidence: the signed report and pack your auditors and supervisors can verify.", "Running it: how Vettor is installed in your environment, and what it never touches."], single=True)}
</section>
{cta("Book a 30-minute demo", "Tell us a little about your AI. We will set up a walkthrough at a time that suits you.", "Book a demo", "/contact/?topic=demo")}'''
page("/demo/", "See Vettor in action · Robrics", "Watch Vettor's discovery find AI in a demo bank, then book a 30-minute walkthrough.", "/vettor/", demo)

# ---------------------------------------------------------------- watch (demo video)
TRANSCRIPT = '<p>Vettor, by Robrics. It finds the AI a firm uses, tests the AI its customers talk to, and proves it.</p><p>Banks and insurers are being asked three questions about their AI. Which AI do you use? Did you test it? And can you prove it? It is getting harder, because AI now arrives inside software firms already pay for, and suppliers change the models behind it without notice.</p><p>Vettor runs inside the firm&#x27;s own environment. Home shows what needs attention across finding, governing, testing and operating AI.</p><p>It connects read-only to Microsoft 365, cloud accounts, code repositories, company laptops and agent platforms.</p><p>It recognises over 150 AI products, features and agents, including AI switched on inside existing software.</p><p>One register of every AI system: an owner, a risk level, an approval decision and the controls that apply.</p><p>When a supplier changes the model behind a tool, Vettor flags it and asks the owner to decide: keep, restrict or withdraw.</p><p>Each bot gets a test plan for its markets. An AI grader, calibrated against human-labelled answers, judges every reply.</p><p>A bereaved customer got a scripted brush-off. Vettor fails the reply, says why, and opens an issue with an owner and a due date.</p><p>A signed test report maps the results to the rules that apply, such as the FCA Consumer Duty, so an auditor can check them.</p><p>Every decision and change is kept in a tamper-evident activity log.</p><p>Leaders see AI risk against the firm&#x27;s appetite, and the decisions waiting for the committee.</p><p>Vettor is ready for pilots with UK firms. It runs in your own environment, and nothing is sent to Robrics. Find out more at robrics.ai.</p>'
watch_video = f'''{page_hero("Watch Vettor in two and a half minutes", "Vettor finds the AI a firm uses, tests the AI its customers talk to, and keeps evidence auditors can check. This walkthrough uses a fictional demo bank.", [("Book a demo", "/contact/?topic=demo"), ("Read the security overview", "/security/")])}
<section class="wrap section demo-run">
<figure class="shot video-shot">
<video controls playsinline preload="metadata" width="1920" height="1080" poster="/assets/img/vettor-demo-poster.webp?v={_ver('assets/img/vettor-demo-poster.webp')}">
<source src="/assets/video/vettor-demo.mp4?v={_ver('assets/video/vettor-demo.mp4')}" type="video/mp4">
Your browser cannot play this video. <a href="/assets/video/vettor-demo.mp4">Download it (MP4, 19 MB)</a>.
</video>
<figcaption>2 min 28 s, narrated, with subtitles. Demo data: Northbridge Bank is fictional.</figcaption></figure>
<details class="transcript"><summary>Read the transcript</summary><div>{TRANSCRIPT}</div></details>
</section>
{cta("See it on your own AI", "A six-week pilot in your environment, with a signed evidence pack at the end.", "Book a demo", "/contact/?topic=pilot")}'''
page("/watch/", "Watch Vettor in action · Robrics", "A two-and-a-half-minute narrated walkthrough of Vettor: finding AI, governing it, testing customer-facing bots and proving it with signed evidence.", "/vettor/", watch_video)

# ---------------------------------------------------------------- sitemap
import datetime as _dt
LASTMOD = _dt.date.today().isoformat()
urls = ["/", "/vettor/", "/demo/", "/watch/", "/solutions/", "/solutions/consumer-duty/", "/solutions/ai-discovery/", "/solutions/ai-agents/", "/solutions/provider-watch/", "/solutions/ai-risk-map/", "/solutions/uk-ai-regulation/", "/security/", "/about/", "/contact/", "/privacy/", "/cookies/", "/terms/", "/accessibility/"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n")
    f.write("</urlset>\n")
print("built", len(urls) + 3, "pages")
