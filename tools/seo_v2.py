"""SEO / GEO fixes from the Dec 16 audit (thetherapyeffect.ca-audit/). Applied only in the
try-out build:  python -I tools/apply_changes.py v2  -> site-v2/
Facts come only from the existing site (fees, hours, insurers, languages, registration #862474,
directory listings). Called by apply_changes.py as apply(docs, site, log).
"""
import json, pathlib, re

SITE = "https://thetherapyeffect.ca"
TODAY = "2026-12-24"
SEO = "SEO/GEO audit"

# Search titles (60 characters max) and descriptions (160 max): search phrase first, plain words.
META = {
    "index": ("Online Therapy in Ontario | The Therapy Effect",
              "Feel like yourself again. Online therapy anywhere in Ontario, including Toronto, Mississauga, Brampton, Hamilton and Ottawa. Free 15-minute call."),
    "about": ("Omer Berih, MSW, RSW | Black Muslim Therapist, Ontario",
              "Meet Omer Berih, MSW, RSW: a Black Muslim Registered Social Worker offering online therapy across Ontario for adults, youth and children."),
    "services": ("Online Therapy Services in Ontario | The Therapy Effect",
                 "Online therapy in Ontario for anxiety, low mood, burnout, kids and teens, newcomers and more. Evenings and weekends. Free 15-minute call."),
    "fees": ("Therapy Fees and Insurance, Ontario | The Therapy Effect",
             "Clear prices: free 15-minute call, $199.99 first appointment, $119.99 sessions. Direct billing with Sun Life and Medavie Blue Cross. IFHP accepted."),
    "faq": ("Online Therapy FAQs, Ontario | The Therapy Effect",
            "Answers about cost, insurance, OHIP, online sessions, interpreters and what to expect from online therapy in Ontario."),
    "contact": ("Book a Free 15-Minute Call | The Therapy Effect",
                "Book a free 15-minute call for online therapy anywhere in Ontario. Evenings and weekends, 7 days a week. No referral needed."),
    "expect": ("What to Expect in Online Therapy | The Therapy Effect",
               "What happens in online therapy: a free 15-minute call, a 60-minute first appointment, then 45-minute sessions. No diagnosis needed."),
    "interpreter": ("Therapy with an Interpreter in Ontario | The Therapy Effect",
                    "Online therapy in Ontario with an interpreter: Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa, Yoruba and more. $24.99 per session."),
    "referrals": ("Referrals for Online Therapy in Ontario | The Therapy Effect",
                  "Referrals from schools, doctors, agencies and employers for online therapy anywhere in Ontario. Evening and weekend times, interpreters, IFHP accepted."),
    "resources": ("Mental Health Resources, Ontario | The Therapy Effect",
                  "Plain-language notes on anxiety, burnout, youth mental health and online therapy in Ontario, plus crisis contacts."),
    "privacy": ("Privacy and Client Policies | The Therapy Effect",
                "How your privacy is protected: confidentiality and its limits, online sessions, consent and cancellation policies."),
    "start": ("Start Online Therapy in Ontario | The Therapy Effect",
              "Book a free 15-minute call for online therapy in Ontario with Omer Berih, MSW, RSW. For adults, youth and children."),
    "mens-therapy": ("Therapy for Men in Ontario | The Therapy Effect", None),
    "job-loss-stress": ("Job Loss Stress Counselling, Ontario | The Therapy Effect", None),
}

PERSON_ADD = {
    "identifier": {"@type": "PropertyValue", "propertyID": "OCSWSSW registration number", "value": "862474"},
    "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "Registered Social Worker (RSW)",
                      "recognizedBy": {"@type": "Organization", "name": "Ontario College of Social Workers and Social Service Workers"}},
    "sameAs": ["https://www.psychologytoday.com/ca/therapists/omer-berih-brampton-on/1892948",
               "https://headsupguys.org/therapist/omer-berih/",
               "https://counsellingconnections.ca/therapist/86a52343-0d92-4bdd-b654-7c976d46e430"],
}
PRACTICE_ADD = {
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                  "opens": "08:00", "closes": "22:00"},
    "priceRange": "$0–$199.99",
    "currenciesAccepted": "CAD",
    "paymentAccepted": "E-transfer, credit card, debit card",
}

SERVICE_LINKS = "\n".join(f"- [{d['name']}]({SITE}/services/{d['slug']}): {d['line']}" for d in
    json.loads((pathlib.Path(__file__).parent / "live_services.json").read_text(encoding="utf-8")))
LLMS = f"""# The Therapy Effect

> Online psychotherapy for adults, youth and children anywhere in Ontario, Canada, with Omer Berih, MSW, RSW, a Registered Social Worker (Ontario College of Social Workers and Social Service Workers, registration #862474). Video sessions only; clients must be in Ontario during the session.

## Key facts
- Free 15-minute call. 60-minute first appointment $199.99. 45-minute sessions $119.99 (CAD).
- Hours: 7 days a week, 8 a.m. to 10 p.m. Eastern Time, subject to availability.
- Insurance: direct billing can be requested (Sun Life, Medavie Blue Cross, TELUS eClaims, GreenShield; coverage depends on the plan). Receipts provided.
- Interim Federal Health Program (IFHP): accepted, with no out-of-pocket cost for covered sessions. IFHP pays 70% and Omer does not collect the 30% co-payment. Needs active IFHP coverage, a referral from a doctor or nurse practitioner, and approval from the program. Details: {SITE}/services/ifhp
- Interpreter-supported therapy can be arranged: Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa, Yoruba and other languages; $24.99 per paid session. Interpreters are for the initial assessment and individual psychotherapy, not the free call.
- No doctor's referral or diagnosis needed, except for IFHP. Omer does not prescribe medication or give formal diagnoses.
- Not a crisis service: in danger call 911; call or text 988 for suicide crisis support.
- Booking: https://thetherapyeffect.janeapp.com/ · Email: info@thetherapyeffect.ca · Phone: (437) 545-1397

## Pages
- [Home]({SITE}/): online therapy anywhere in Ontario
- [Meet Omer Berih]({SITE}/about): background, education, registration
- [Services]({SITE}/services): all areas of focus
{SERVICE_LINKS}
- [Fees and insurance]({SITE}/fees)
- [Interpreter support]({SITE}/interpreter)
- [Therapy for men]({SITE}/mens-therapy)
- [FAQ]({SITE}/faq)
- [Referrals]({SITE}/referrals)
"""


def _set_meta(s, prop, value, attr="property"):
    tag = f'<meta {attr}="{prop}" content="{value}"/>'
    pat = re.compile(rf'<meta {attr}="{re.escape(prop)}" content="[^"]*"\s*/?>')
    return pat.sub(tag, s, count=1) if pat.search(s) else s.replace("</head>", tag + "</head>", 1)


def _patch_jsonld(s, fn):
    def sub(m):
        try:
            data = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        fn(data)
        return m.group(1) + json.dumps(data, ensure_ascii=False) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', sub, s, flags=re.S)


def _walk(node, fn):
    if isinstance(node, dict):
        fn(node)
        for v in node.values():
            _walk(v, fn)
    elif isinstance(node, list):
        for v in node:
            _walk(v, fn)


def apply(docs, site, log):
    esc = lambda t: t.replace("&", "&amp;").replace('"', "&quot;")
    services = [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": re.search(r"<title>(.*?) \|", s).group(1), "url": f"{SITE}/{p}",
                 "areaServed": "Ontario, Canada", "provider": {"@id": f"{SITE}/#practice"}}} for p, s in docs.items() if p.startswith("services/")]
    for page, s in docs.items():
        slug = "" if page == "index" else page
        url = f"{SITE}/{slug}"
        title, desc = META.get(page, (None, None))
        if title:
            s = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", s, count=1)
        if desc:
            s = re.sub(r'<meta name="description" content="[^"]*"\s*/?>', f'<meta name="description" content="{esc(desc)}"/>', s, count=1)
        title = re.search(r"<title>(.*?)</title>", s).group(1)
        desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
        # share previews: real image, and each page's own title/description/url
        s = _set_meta(s, "og:title", title)
        s = _set_meta(s, "og:description", desc)
        s = _set_meta(s, "og:url", url)
        s = _set_meta(s, "og:type", "website")
        s = _set_meta(s, "og:image", f"{SITE}/og.jpg")
        # structured data: verified credential, hours, prices, directory profiles
        def fix(node):
            if node.get("@id") == f"{SITE}/#omer" and node.get("@type") == "Person":
                node.update(PERSON_ADD)
            if node.get("@id") == f"{SITE}/#practice" and "@type" in node:  # the practice itself, not links to it
                node.update(PRACTICE_ADD)
                if "hasOfferCatalog" in node:
                    node["hasOfferCatalog"]["itemListElement"] = services
        s = _patch_jsonld(s, lambda d: _walk(d, fix))
        if page.startswith("services/"):
            crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "The Therapy Effect", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": f"{SITE}/services"},
                {"@type": "ListItem", "position": 3, "name": title.split(" | ")[0], "item": url}]}
            s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(crumbs, ensure_ascii=False) + "</script></head>", 1)
        docs[page] = s.replace("Sun Life, Medavie Blue Cross and TELUS eClaims", "Sun Life, Medavie Blue Cross, TELUS eClaims and GreenShield")  # Omer added GreenShield

    # home: preload the hero photo in the small modern format, not the 100 KB JPEG
    old = '<link rel="preload" as="image" href="/images/omer.jpg"/>'
    assert old in docs["index"]
    docs["index"] = docs["index"].replace(old, '<link rel="preload" as="image" href="/images/omer.webp" imagesrcset="/images/omer-320.webp 320w, /images/omer.webp 640w" imagesizes="(min-width: 768px) 46vw, 100vw"/>')

    # accessibility: mark the page's main content so screen readers can skip the logo and menu
    for page in docs:
        assert docs[page].count('<div id="main" class="flex-1">') == 1, page
        docs[page] = docs[page].replace('<div id="main" class="flex-1">', '<div id="main" class="flex-1" role="main">')

    (site / "llms.txt").write_text(LLMS, encoding="utf-8")
    sm = (site / "sitemap.xml").read_text(encoding="utf-8")
    sm = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{TODAY}</lastmod>", sm)
    sm = re.sub(r"(<loc>[^<]*</loc>)(</url>)", rf"\1<lastmod>{TODAY}</lastmod>\2", sm)
    (site / "sitemap.xml").write_text(sm, encoding="utf-8")

    for label, why in [
        ("SEO · Search titles and descriptions rewritten (every page)", "Search phrase first, 60 characters or less for titles and 160 for descriptions, no keyword stuffing like “virtual therapy Ontario”. Fixes the 4 over-long titles, the over-long home description and the Referrals mismatch the audit found."),
        ("SEO · Share previews fixed on every page", "Shared links had no image and every page showed the same title. Each page now shares its own title, description, address and the site’s share image."),
        ("SEO · Structured data: registration #862474, credential, hours, prices, directory profiles", "Lets Google and AI assistants verify who Omer is. Searching his name returned nothing in the audit. Facts are only those already on the site."),
        ("SEO · Faster home page: hero photo preloaded in a small format", "The page preloaded a 100 KB JPEG. It now preloads the 17 KB version of the hero photo."),
        ("SEO · New /llms.txt", "A plain summary for AI assistants: who, where, prices, hours, insurance, languages and booking. The live site returns 404 for it today."),
        ("SEO · Sitemap: every page dated Dec 24, 2026", "The new service pages had no date, and every page changed, so search engines know to re-read them."),
    ]:
        log.append({"n": len(log) + 1, "page": "*", "hits": 1, "label": label, "before": "", "after": "", "why": SEO + ": " + why, "highlight": False})
