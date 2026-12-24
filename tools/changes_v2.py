"""Version 2: extra changes on top of tools/changes.py, built into site-v2/ by
    python -I tools/apply_changes.py v2
Service pages use the text on Omer's live site (live_services.json). IFHP rules come from canada.ca, the
Medavie Blue Cross benefit grid (July 31, 2026) and its provider handbook. No other claims.
"""

import json, pathlib

BOOK = "https://thetherapyeffect.janeapp.com/"
V2 = "Version 2"

# Omer's own service text, saved from the live site on Dec 23, 2026. His words win; only the layout is ours.
SERVICES = json.loads((pathlib.Path(__file__).parent / "live_services.json").read_text(encoding="utf-8"))
NAMES = {d["slug"]: d["name"] for d in SERVICES}

# ---------------------------------------------------------------- home: "What I can help with" chooser
CHOOSER = [(d["name"], d["line"], "/services/" + d["slug"]) for d in SERVICES] + [
    ("Not sure yet?", "Book the free call, and we’ll figure it out together.", BOOK)]
CHOOSER_HTML = (
    '<section class="bg-paper" {chg}><div class="container-page py-10 md:py-14">'
    '<h2 class="font-display text-3xl text-forest md:text-4xl">What I can help with</h2>'
    '<p class="mt-4 max-w-3xl text-ink-soft">Choose a topic to read more, or start with a free consultation and we will work out the right fit together.</p>'
    '<ul class="mt-8 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">' + "".join(
        '<li><a class="choose-tile flex h-full flex-col rounded-2xl border border-line bg-cream px-4 py-3 no-underline" href="%s">'
        '<span class="choose-title font-semibold text-forest">%s<span class="choose-arrow" aria-hidden="true">→</span></span>'
        '<span class="mt-1 text-ink-soft">%s</span></a></li>' % (href, title, line)
        for title, line, href in CHOOSER) +
    '</ul></div></section>')

# ---------------------------------------------------------------- footer: directory badges (were "Find us" mid-page)
DIRECTORIES = [
    ("Psychology Today", "https://www.psychologytoday.com/ca/therapists/omer-berih-brampton-on/1892948"),
    ("Black Mental Health Canada", "https://blackmentalhealth.ca"),
    ("Counselling Connections", "https://counsellingconnections.ca/therapist/86a52343-0d92-4bdd-b654-7c976d46e430"),
    ("Heads Up Guys", "https://headsupguys.org/therapist/omer-berih/"),
    ("Google Business Profile", "https://share.google/HDUHzg4Vjh9LVU9kv"),
]
FOOTER_BADGES = (
    '<div class="mt-6" {chg}><p class="text-xs font-semibold tracking-[0.16em] text-cream/60 uppercase">Find me on</p>'
    '<ul class="mt-3 flex flex-wrap gap-2">' + "".join(
        '<li><a class="inline-block rounded-full border border-white/10 px-3 py-1.5 text-sm text-cream/90 no-underline hover:text-cream" href="%s" target="_blank" rel="noreferrer">%s</a></li>' % (u, n)
        for n, u in DIRECTORIES) + '</ul></div>')

CHIP = '<li class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm text-ink">%s</li>'
CHIP_BOLD = '<li class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm font-semibold text-ink">%s</li>'
OLD_CHIPS = ["Registered Social Worker · OCSWSSW #862474", "Direct billing: Sun Life, Medavie Blue Cross", "IFHP accepted",
             "Interpreters in 8+ languages", "7 days a week, 8 a.m. to 10 p.m.", "Online anywhere in Ontario"]
NEW_CHIPS = ["Registered Social Worker · OCSWSSW #862474", "7 days a week, 8 a.m. to 10 p.m.", "Direct billing: Sun Life, Medavie Blue Cross",
             "IFHP accepted", "Interpreters in 8+ languages", "Online anywhere in Ontario"]

FOOTER_LINKS = [("Therapy covered by IFHP", "/services/ifhp"), ("Therapy for newcomers", "/services/newcomers"), ("BIPOC therapy", "/services/bipoc"),
                ("Therapy for men", "/mens-therapy"), ("Job loss stress", "/job-loss-stress")]

OMER = "From Omer’s live site"
IFHP = "IFHP: it costs money, just not out of the client’s pocket"
INTERPRETER = "Omer pays for interpreters, so they can only be requested for the two paid appointments"

HERO = (
    '<section class="bg-paper" {chg}><div class="container-page grid items-center gap-10 py-12 md:grid-cols-[1.05fr_0.95fr] md:py-14"><div>'
    '<p class="text-xs font-semibold tracking-[0.18em] text-rust uppercase">The Therapy Effect</p>'
    '<h1 class="mt-3 font-display text-3xl leading-[1.15] text-forest sm:text-4xl md:text-5xl">Virtual Psychotherapy in Ontario for Adults, Children and Youth</h1>'
    '<p class="mt-5 font-display text-xl text-forest md:text-2xl">Compassionate, culturally responsive therapy with Omer Berih, MSW, RSW.</p>'
    '<p class="mt-5 max-w-xl text-base text-ink-soft">Life can bring challenges that feel hard to carry alone. Whether it is anxiety, low mood, stress, a difficult relationship, or a big change, therapy can give you room to pause and move forward. You do not need to have everything figured out to begin.</p>'
    '<div class="mt-6 flex flex-wrap gap-3"><a class="btn btn-accent" href="%s">Book a free 15-minute consultation</a><a class="btn btn-ghost" href="/services">Explore services</a></div></div>'
    '<figure class="overflow-hidden rounded-card"><picture><source type="image/webp" srcSet="/images/omer-320.webp 320w, /images/omer.webp 640w" sizes="(min-width: 768px) 46vw, 100vw"/>'
    '<img src="/images/omer.jpg" width="1200" height="1200" fetchPriority="high" alt="Omer Berih, MSW, RSW, Registered Social Worker and psychotherapist in Ontario" class="hero-photo h-auto w-full"/></picture></figure></div></section>' % BOOK)
APPROACH = (
    '<section class="bg-cream" {chg}><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">Therapy that meets you where you are</h2>'
    '<p class="mt-4 max-w-3xl text-ink-soft">Everyone has a different story. Your experiences, culture, identity, relationships, and circumstances all shape your wellbeing. Therapy should see the whole person, not only the problem you came in with.</p>'
    '<ul class="mt-6 grid gap-3 sm:grid-cols-2">' + "".join('<li class="rounded-card border border-line bg-paper px-4 py-3 text-ink-soft">%s</li>' % t for t in (
        "Client-centred and collaborative", "Trauma-informed and strengths-based", "Culturally responsive", "Anti-oppressive and inclusive", "Focused on your own needs and goals"))
    + '</ul></div></section>')
SERVICE_LIST = '<section class="bg-cream text-ink" {chg}><div class="container-page py-10 md:py-14"><div class="grid gap-4">' + "".join(
    '<article class="grid gap-3 rounded-card border border-line bg-paper p-6 md:grid-cols-[4rem_1fr] md:p-8"><p class="font-display text-2xl text-rust">%02d</p><div>'
    '<h2 class="font-display text-2xl text-forest">%s</h2><p class="mt-2 max-w-3xl text-ink-soft">%s</p>'
    '<p class="mt-3"><a class="font-semibold text-forest underline-offset-4 hover:underline" href="/services/%s">%s</a></p></div></article>' % (i, d["name"], d["line"], d["slug"], d["link"])
    for i, d in enumerate(SERVICES, 1)) + '</div></div></section>'

# the inquiry forms, exactly as on the original pages
FIELD = 'class="w-full rounded-xl border border-line-strong bg-cream px-3 py-3 text-base font-normal text-ink"'
CATEGORY = '<label class="grid gap-1.5 text-sm font-medium text-ink md:col-span-2">Nature of inquiry<select name="category" ' + FIELD + ' required="">%s</select></label>'
INTERPRETER_PAGE_OPTIONS = '<option>Free consultation</option><option>Initial assessment</option><option>Ongoing sessions</option><option selected="">Interpreter request</option><option>Organizational referral</option><option>Fees or insurance question</option><option>Something else (administrative)</option>'
WANTS = '<label class="grid gap-1.5 text-sm font-medium text-ink">Spoken-language interpreter requested?<select name="interpreter" ' + FIELD + '>%s</select></label>'
LANGUAGE = '<label class="grid gap-1.5 text-sm font-medium text-ink ">Preferred language<input type="text" ' + FIELD + ' name="language"/></label>'
DIALECT = '<label class="grid gap-1.5 text-sm font-medium text-ink md:col-span-2">Dialect or regional variation, if relevant<input type="text" ' + FIELD + ' name="dialect"/></label>'

CHANGES_V2 = [
    {"page": "*", "label": "Footer links to the 4 pages nothing linked to",
     "html_find": '<li><a class="text-cream/90 no-underline hover:text-cream" href="/privacy">Privacy and Policies</a></li></ul>',
     "html_new": '<li><a class="text-cream/90 no-underline hover:text-cream" href="/privacy">Privacy and Policies</a></li>' + "".join(
         '<li><a class="text-cream/90 no-underline hover:text-cream" href="%s">%s</a></li>' % (u, t) for t, u in FOOTER_LINKS) + '</ul>',
     "why": "SEO: Newcomers, Black clients, Men's therapy and Job loss had no links pointing to them, so Google crawls them less and treats them as less important. A discreet footer link on every page fixes that."},
    {"page": "index", "label": "V2 · Trust strip: hours moved to second, all chips bold",
     "html_find": "".join(CHIP % t for t in OLD_CHIPS), "html_new": "".join(CHIP_BOLD % t for t in NEW_CHIPS),
     "why": V2 + ": hours are a top question (people work 9 to 5), so they come right after the credential. Bold makes the proof points catch the eye."},
    {"page": "index", "label": "V2 · “Areas of focus” (12 cards) becomes a “What I can help with” chooser",
     "section_with": "Areas of focus", "html_new": CHOOSER_HTML,
     "why": V2 + ": the 12 cards were a quarter of the page, and all 12 “Read more” links went to the same page. Now Omer’s 14 topics in his own words, each linking to its own page."},
    {"page": "index", "label": "V2 · “Therapy that fits around your life” removed (hours and fees already in the trust strip)",
     "section_with": "Therapy that fits around your life", "html_new": "",
     "why": V2 + ": hours were on the home page 3 times. The trust strip and footer keep them, and the steps section keeps the session lengths and prices."},
    {"page": "index", "label": "V2 · “Use your workplace benefits” band merged into the trust strip",
     "section_with": "Use your workplace benefits", "html_new": "",
     "why": V2 + ": insurance was said twice. The trust strip already shows direct billing and IFHP, and gets the coverage-check line below."},
    {"page": "index", "label": "V2 · Coverage-check line added to the trust strip",
     "html_find": "Online anywhere in Ontario</li></ul>",
     "html_new": 'Online anywhere in Ontario</li></ul><p class="mt-4 text-ink-soft" {chg}>Your work benefits may cover it. Tell me your insurer when you book, and I’ll check. <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/fees">See fees</a></p>',
     "why": V2 + ": keeps the money reassurance from the removed benefits band, in one line."},
    {"page": "index", "label": "V2 · “Find us” section removed from the middle of the page",
     "section_with": "Find us", "html_new": "",
     "why": V2 + ": those links sent visitors away to other websites right before the booking steps. They now live in the footer."},
    {"page": "*", "label": "V2 · Directory links as small badges in the footer",
     "html_find": '<div class="mt-6"><a class="btn bg-rust text-[#fffaf4]"',
     "html_new": FOOTER_BADGES + '<div class="mt-6"><a class="btn bg-rust text-[#fffaf4]"',
     "why": V2 + ": third-party proof where people look for it (the footer), like the strongest competitor sites, without pulling them off the page mid-funnel."},

    # ------------------------------------------------------------ Dec 23: Omer's hero, IFHP and interpreter rules
    {"page": "index", "label": "Hero now matches Omer’s own home page", "section_with": "Feel like yourself again.", "html_new": HERO,
     "why": OMER + ": same headline, text, photo and buttons as his live site."},
    {"page": "index", "label": "Intro paragraphs removed (the new hero says the same thing)", "section_with": "Life can feel hard to handle alone.", "html_new": "",
     "why": OMER + ": his hero already has this paragraph."},
    {"page": "index", "label": "“Therapy that meets you where you are” added", "html_find": 'href="/fees">See fees</a></p></div></section>',
     "html_new": 'href="/fees">See fees</a></p></div></section>' + APPROACH, "why": OMER + ": his section, from his live site."},
    {"page": "index", "label": "Button to the IFHP requirements", "html_find": '<a class="btn btn-ghost mt-6" href="/interpreter">Learn about interpreter support</a>',
     "html_new": '<div class="mt-6 flex flex-wrap gap-3" {chg}><a class="btn btn-primary" href="/services/ifhp">See if you qualify</a><a class="btn btn-ghost" href="/interpreter">Learn about interpreter support</a></div>',
     "why": IFHP + ": anyone who reads “no out-of-pocket cost” can check the requirements in one click."},
    {"page": "faq", "label": "Link from the newcomer question to the IFHP requirements", "html_find": "See the IFHP page for the full list.</p>",
     "html_new": '<a class="font-semibold text-forest underline-offset-4 hover:underline" href="/services/ifhp" {chg}>See if you qualify</a></p>', "why": IFHP},
    {"page": "services", "label": "Services list: Omer’s 14 topics, each with its own page", "section_with": "Child and youth psychotherapy", "html_new": SERVICE_LIST,
     "why": OMER + ": his topics and descriptions, in our cards."},
    {"page": "faq", "label": "Interpreters: paid appointments only", "html_find": "Support for the free consultation is not guaranteed.",
     "html_new": "Interpreters are for the initial assessment and individual psychotherapy, not the free consultation.", "why": INTERPRETER},
    {"page": "interpreter", "label": "Interpreters: paid appointments only", "html_find": "Interpreter support for that brief call is not guaranteed and must be requested separately. The $24.99 fee does not apply to it.",
     "html_new": "Interpreters are not available for that call. They are for the initial assessment and individual psychotherapy.", "why": INTERPRETER},
    {"page": "interpreter", "label": "Form: only the two appointments that can have an interpreter", "html_find": CATEGORY % INTERPRETER_PAGE_OPTIONS,
     "html_new": '<label class="grid gap-1.5 text-sm font-medium text-ink md:col-span-2" {chg}>Which appointment is the interpreter for?<select name="category" ' + FIELD + ' required=""><option value="Interpreter request: Initial assessment">Initial assessment (60 minutes)</option><option value="Interpreter request: Individual psychotherapy">Individual psychotherapy (45 minutes)</option></select></label>',
     "why": INTERPRETER},
    {"page": "interpreter", "label": "Form: “interpreter requested?” removed (this form is the request)", "html_find": WANTS % "<option>No</option><option selected=\"\">Yes</option><option>Not sure yet</option>", "html_new": "", "why": INTERPRETER},
    {"page": "interpreter", "label": "Form: dialect sits beside language", "html_find": DIALECT, "html_new": DIALECT.replace(" md:col-span-2", ""), "why": "Design: fills the gap the removed field left."},
] + [
    {"page": p, "label": "Form: interpreter requests go to the interpreter form", "html_find": WANTS % '<option selected="">No</option><option>Yes</option><option>Not sure yet</option>' + LANGUAGE + DIALECT,
     "html_new": '<p class="text-sm text-ink-soft md:col-span-2" {chg}>Need an interpreter? <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/interpreter">Use the interpreter request form</a>.</p>', "why": INTERPRETER}
    for p in ("contact", "referrals")
] + [
    {"page": p, "label": "Form: “Interpreter request” option removed", "html_find": "<option>Interpreter request</option>", "html_new": "", "why": INTERPRETER} for p in ("contact", "referrals")
]

# ---------------------------------------------------------------- one page per service: his words, our layout
HEAD = '<h2 class="font-display text-3xl text-forest md:text-4xl">%s</h2>'
STEPS = [
    ("Book a free consultation", "A free 15-minute conversation to ask questions and see whether we are a good fit."),
    ("Complete your initial assessment", "A 60-minute appointment ($199.99) to talk about your concerns, strengths, and goals."),
    ("Begin ongoing sessions", "Work toward your goals in 45-minute sessions ($119.99)."),
]
PRACTICAL = [
    ("Online, anywhere in Ontario", "Sessions are virtual, for clients physically located in Ontario."),
    ("Seven days a week", "8:00 a.m. to 10:00 p.m. Eastern Time, subject to availability."),
    ("Insurance", 'Direct billing with Sun Life, Medavie Blue Cross, TELUS eClaims and GreenShield. Coverage depends on your plan. Receipts are provided. <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/fees">See fees</a>'),
    ("IFHP accepted", 'No out-of-pocket cost for sessions IFHP covers. <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/services/ifhp">See if you qualify</a>'),
    ("Therapy in your language", 'You can request an interpreter for the assessment and ongoing sessions. $24.99 per paid appointment. <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/interpreter">Interpreter support</a>'),
    ("Not a crisis service", "If you are in immediate danger, call 911. In Canada, you can call or text 988 for suicide crisis support."),
]
# IFHP only. Sources: canada.ca eligibility and coverage pages; Medavie supplemental benefit grid, July 31, 2026
# (codes 0228CI/CIV, notes 2 to 4, and 0294CI for interpreters); Medavie provider handbook (waiving the co-payment).
IFHP_COST = [
    ("You pay $0", "There’s no fee and no surprise bill for any session IFHP approves and covers."),
    ("IFHP covers 70%", "The Interim Federal Health Program is a Government of Canada health plan. It pays its share directly to me, so you don’t have to send in any claims."),
    ("I waive the other 30%", "Since May 2026, IFHP clients are usually asked to pay this part. I don’t charge it, because cost shouldn’t stand between you and support while you’re building a new life."),
]
IFHP_NEEDS = [
    ("You have active IFHP coverage", "This is mostly for refugee claimants, resettled refugees, and people who were recently accepted as protected persons. Some people with a temporary resident permit as a victim of human trafficking or family violence are covered too."),
    ("You have your IFHP document", "Your Acknowledgement of Claim letter, Refugee Protection Claimant Document, Refugee Protection Identity Document, or Interim Federal Health Certificate."),
    ("You have a referral", "A letter from a doctor or nurse practitioner that gives your diagnosis and prescribes therapy. IFHP asks for this. Seeing a doctor is free under IFHP."),
    ("You have no other plan that covers therapy", "IFHP does not pay for care you can claim under another plan, such as benefits from a job."),
    ("IFHP approves your sessions", "I send the request after your assessment. IFHP can approve up to 10 one-hour sessions in a calendar year."),
    ("You are in Ontario", "Sessions are online. You need to be in Ontario during each one."),
]
IFHP_STEPS = [
    ("Get your referral letter", "Ask a doctor or nurse practitioner for a letter that prescribes therapy."),
    ("Book and mention IFHP", "Start with the free 15-minute consultation, or have your settlement worker contact me. Have your IFHP document ready, and I will check your coverage."),
    ("Assessment, then approval", "We do your 60-minute assessment, and I ask IFHP to approve your sessions. Therapy starts once they say yes."),
]
IFHP_FAQ = [
    ["Is therapy really free with IFHP?", "It is not free, but you do not pay out of your pocket. IFHP pays 70% of the cost, and I do not collect the 30% that is left."],
    ["I am new to Canada. Do I have IFHP?", "Not always. Most permanent residents, students and workers do not. If you are not sure, check your immigration documents or call Medavie Blue Cross, who run the program, at 1-888-614-1880."],
]
LINK = '<a class="font-semibold text-forest underline-offset-4 hover:underline" href="%s" target="_blank" rel="noreferrer">%s</a>'


def cards(items, cols="sm:grid-cols-2 lg:grid-cols-3", bg="bg-paper"):
    return ('<div class="mt-8 grid gap-4 %s">' % cols + "".join(
        '<div class="rounded-card border border-line %s p-6"><h3 class="font-display text-2xl text-forest">%s</h3><p class="mt-3 text-ink-soft">%s</p></div>' % (bg, t, d)
        for t, d in items) + '</div>')


def steps(items):
    return '<ol class="mt-8 grid gap-4 md:grid-cols-3">' + "".join(
        '<li class="rounded-card border border-line bg-paper p-6"><p class="font-display text-3xl text-rust">0%d</p><h3 class="mt-2 font-display text-2xl text-forest">%s</h3><p class="mt-2 text-ink-soft">%s</p></li>' % (i, t, d)
        for i, (t, d) in enumerate(items, 1)) + '</ol>'


def section(bg, inner):
    return '<section class="%s"><div class="container-page py-10 md:py-14">%s</div></section>' % (bg, inner)


def faq_rows(items):
    return "".join(
        '<details class="group px-5 py-4"><summary class="cursor-pointer list-none font-semibold text-forest marker:content-none [&amp;::-webkit-details-marker]:hidden">'
        '<span class="flex items-start justify-between gap-4">%s<span aria-hidden="true" class="text-rust group-open:rotate-45">+</span></span></summary><p class="mt-3 text-ink-soft">%s</p></details>'
        % (q, a) for q, a in items)


def service_page(d):
    ifhp = d["slug"] == "ifhp"
    faq = d["faq"]
    helps = list(d["help"])
    if ifhp:
        faq = IFHP_FAQ + faq
        # his line says the $24.99 fee is separate, but IFHP itself can cover interpreters for therapy
        helps[-1] = "Interpreter support can be requested in Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa, or Yoruba. IFHP can cover an interpreter for therapy, with approval. I confirm availability and any cost with you before a paid appointment."
        middle = (
            section("bg-cream", HEAD % "Get the support you need, with nothing out of your pocket" + '<p class="mt-4 max-w-3xl text-lg text-ink-soft">Have someone to talk to, and room to start feeling like yourself again, without worrying about the cost. Therapy still costs money, but you are not the one paying for it.</p>' + cards(IFHP_COST)) +
            section("bg-paper", HEAD % "See if you qualify" + '<p class="mt-4 max-w-3xl text-ink-soft">You need all of these.</p>' + cards(IFHP_NEEDS, bg="bg-cream") +
                    '<p class="mt-6 max-w-3xl text-ink-soft">Not sure? Check ' + LINK % ("https://www.canada.ca/en/immigration-refugees-citizenship/services/refugees/help-within-canada/health-care/interim-federal-health-program/eligibility.html", "who is eligible on Canada.ca") +
                    ", sign in to the " + LINK % ("https://ifhp-beneficiary.medaviebc.ca/en/sign-in", "IFHP portal") + ", or call Medavie Blue Cross at 1-888-614-1880.</p>") +
            section("bg-cream", HEAD % "How to start" + steps(IFHP_STEPS) +
                    '<p class="mt-6 max-w-3xl text-ink-soft">IFHP sets the rules and makes the final decision. If something is not covered, the prices on the <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/fees">Fees and Insurance</a> page apply, and we talk about it before you are billed.</p>'))
    else:
        middle = section("bg-paper", HEAD % d["show_head"] + '<ul class="mt-8 grid gap-3 sm:grid-cols-2">' + "".join(
            '<li class="rounded-2xl border border-line bg-cream px-4 py-3 text-ink">%s</li>' % x for x in d["show"]) + '</ul>')
    faq_html = faq_rows(faq)
    chip = '<li><a class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm text-ink no-underline hover:bg-cream-deep" href="%s">%s</a></li>'
    related = "".join(chip % ("/services/" + r, NAMES[r]) for r in d["related"]) + chip % ("/services", "All services")
    second = '<a class="btn btn-ghost" href="/fees">See fees</a>' if not ifhp else '<a class="btn btn-ghost" href="/interpreter">Interpreter support</a>'
    body = (
        '<section class="bg-paper" {chg}><div class="container-page py-12 md:py-14">'
        '<p class="text-xs font-semibold tracking-[0.18em] text-rust uppercase">Services</p>'
        '<h1 class="mt-3 max-w-3xl font-display text-3xl leading-[1.15] text-forest sm:text-4xl md:text-5xl">%s</h1>'
        '<p class="mt-5 max-w-3xl text-lg text-ink-soft">%s</p>'
        '<div class="mt-6 flex flex-wrap gap-3"><a class="btn btn-accent" href="%s">Book your free 15-minute call</a>%s</div></div></section>'
        % (d["h1"], "Covered by the Interim Federal Health Program? You can get virtual therapy here with no out-of-pocket cost. See what you need below." if ifhp else d["intro"], BOOK, second) +
        '<section class="bg-cream"><div class="container-page grid gap-10 py-10 md:grid-cols-2 md:py-14">' + HEAD % "Who this is for" +
        '<p class="text-lg text-ink-soft">%s</p></div></section>' % d["who"] +
        middle +
        '<section class="bg-paper"><div class="container-page py-10 md:py-14">' + HEAD % "How I can help" + '<div class="mt-4 max-w-3xl space-y-4 text-ink-soft">' +
        "".join("<p>%s</p>" % p for p in helps) +
        '<p>Omer Berih is a Registered Social Worker with the Ontario College of Social Workers and Social Service Workers (#862474) and a psychotherapist. He holds a Master of Social Work and a Bachelor of Social Work from Wilfrid Laurier University. <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/about">Meet Omer</a></p></div></div></section>' +
        ("" if ifhp else section("bg-cream", HEAD % "Getting started is simple" + steps(STEPS)) +
         section("bg-paper", HEAD % "The practical details" + cards(PRACTICAL, bg="bg-cream"))) +
        section("bg-cream", HEAD % "Questions people ask" + '<div class="mx-auto mt-8 max-w-3xl divide-y divide-line rounded-card border border-line bg-paper">' + faq_html + '</div>') +
        section("bg-paper", '<h2 class="font-display text-2xl text-forest">Related services</h2><ul class="mt-4 flex flex-wrap gap-2">' + related + '</ul>'
                '<div class="mt-10 flex flex-col items-start gap-4 rounded-card bg-forest px-6 py-8 text-cream md:flex-row md:items-center md:justify-between">'
                '<p class="font-display text-2xl">You don’t need to have everything figured out to begin.</p>'
                '<a class="btn bg-rust text-[#fffaf4]" href="%s">Book your free 15-minute call</a></div>' % BOOK))
    return {"slug": "services/" + d["slug"], "title": d["title"], "body": body, "faq": faq,
            "description": "Virtual therapy with no out-of-pocket cost if you have IFHP coverage. See who qualifies, what you need, and how to start. Interpreters available." if ifhp else d["description"],
            "why": (IFHP + ". Explains the 70/30 split and lists every requirement, checked against the official IFHP rules.") if ifhp else OMER + ": his page, word for word, in our layout."}


NEW_PAGES = [service_page(d) for d in SERVICES]
# Omer's versions replace these two; vercel.json sends the old addresses to /services/...
REPLACED_PAGES = ["newcomers", "black-clients"]

# Fees page: what you get with each appointment. Shortened from the user's text (Dec 24) so it stays easy to skim on a phone.
FEE_SECTIONS = [
    {"id": "consultation", "name": "Free 15-minute consultation", "price": "$0", "length": "15 minutes",
     "lead": "Get your questions answered and know if this is right for you.",
     "button": '<a class="btn btn-accent" href="%s">Book your free 15-minute call</a>' % BOOK,
     "parts": [
         ("See if we’re a good fit", "Starting therapy can feel like a big step. You might be wondering what to say, or whether this therapist will understand you. That’s why we begin with a free, no-pressure conversation."),
         ("Say what you want from therapy", "Tell me in general terms what brings you to therapy and what you hope to get from it. Perhaps you want someone who mostly listens, someone who offers practical tools, or a mix of both. I’ll be honest about what I can offer."),
         ("Nothing to prepare", "You don’t need to go into trauma or share your full story. Ask about my approach, scheduling, fees or how virtual sessions work. There’s no obligation to continue."),
     ]},
    {"id": "assessment", "name": "Initial assessment", "price": "$199.99", "length": "60 minutes",
     "lead": "Get clear on what’s going on and what you want to change. You leave with a starting plan: your goals and how we’ll work toward them.",
     "button": '<a class="btn btn-ghost" href="/contact">Ask about an assessment</a>',
     "parts": [
         ("Be seen as a whole person", "We’ll get to know you as a whole person, not only the concern that brought you here. We’ll talk about your background, your history and your health, along with your mood, stress, sleep, energy and how you’ve been managing day to day."),
         ("Build on your strengths", "We may also discuss your relationships, work or school, culture, faith, past therapy and current supports. Just as important, we’ll look at your strengths and the ways you’ve already been getting through difficult times."),
         ("Set goals that matter to you", "You might want to feel calmer, sleep better, set boundaries, work through a loss or understand yourself more clearly. It’s okay if you aren’t sure yet. We’ll shape realistic goals together, and you can share at your own pace."),
     ],
     "note": ("Only want the assessment?", "I also offer standalone assessments for people who want an assessment without committing to ongoing therapy. These assessments do not provide a medical or psychiatric diagnosis.")},
    {"id": "sessions", "name": "Ongoing sessions", "price": "$119.99", "length": "45 minutes",
     "lead": "Each session moves you toward your goals, with strategies you use during your week and regular check-ins on what’s working.",
     "parts": [
         ("A space that’s yours", "Ongoing sessions give you a consistent, private space to talk through what’s been happening, what felt difficult and what went well."),
         ("Handle the hard moments", "We’ll explore ways to manage overwhelming feelings, prepare for a hard conversation or respond to a stressful event. If something doesn’t help, that’s useful information, not a failure, and we adjust."),
         ("Support that changes with you", "Some weeks you may want to focus on something urgent, while other weeks we may return to longer-term goals. We’ll review your progress from time to time and decide together how often to meet."),
     ]},
]


def fee_section(f):
    return ('<article id="%s" class="fee-section rounded-card border border-line bg-paper p-6 md:p-8"><div>'
            '<h2 class="font-display text-3xl text-forest">%s</h2>'
            '<p class="mt-3"><span class="font-display text-4xl text-rust">%s</span> <span class="text-muted">%s</span></p>'
            '<p class="mt-4 text-lg text-ink">%s</p>' % (f["id"], f["name"], f["price"], f["length"], f["lead"]) +
            ('<p class="mt-5">%s</p>' % f["button"] if "button" in f else "") + '</div><div class="space-y-4">' +
            "".join('<div><h3 class="font-semibold text-forest">%s</h3><p class="mt-2 text-ink-soft">%s</p></div>' % part for part in f["parts"]) +
            ('<div class="rounded-xl bg-cream-deep px-4 py-3"><h3 class="font-semibold text-forest">%s</h3><p class="mt-2 text-ink-soft">%s</p></div>' % f["note"] if "note" in f else "") +
            '</div></article>')


FEE_CARDS = '<div class="mt-10 grid gap-4 md:grid-cols-3"><article class="rounded-card border border-line bg-paper p-6"><h2 class="font-display text-2xl text-forest">Complimentary consultation — $0</h2><p class="mt-3 text-ink-soft">A 15-minute conversation to learn about services, ask questions and explore fit. It is not a full session or clinical assessment. There is no obligation to proceed.</p></article><article class="rounded-card border border-line bg-paper p-6"><h2 class="font-display text-2xl text-forest">Initial assessment — $199.99</h2><p class="mt-3 text-ink-soft">60 minutes to understand concerns, experiences, strengths and goals. It may include presenting concerns, relevant history, current challenges, supports, collaborative goals and initial treatment planning.</p></article><article class="rounded-card border border-line bg-paper p-6"><h2 class="font-display text-2xl text-forest">Individual psychotherapy — $119.99</h2><p class="mt-3 text-ink-soft">45 minutes. Ongoing sessions are a place to work toward your goals, reflect on progress and develop strategies that support well-being.</p></article></div>'
CHANGES_V2 += [
    {"page": "fees", "label": "Fees: what you get with each appointment", "html_find": FEE_CARDS,
     "html_new": '<div class="fee-list" {chg}>' + "".join(map(fee_section, FEE_SECTIONS)) + '</div>',
     "why": "People see everything they get for the price, and that they can book the assessment on its own."},
] + [
    {"page": "fees", "label": "Fees table: links to the details", "html_find": '<td class="px-4 py-3 text-ink-soft tabular-nums">%s</td>' % old,
     "html_new": '<td class="px-4 py-3 text-ink-soft tabular-nums">' + '<a class="font-semibold text-forest underline-offset-4 hover:underline" href="/fees#%s">%s</a>' % (anchor, new) + '</td>',
     "why": "One tap from the price to what’s included."}
    for old, anchor, new in (("Complimentary consultation", "consultation", "Free 15-minute consultation"),
                             ("Initial assessment", "assessment", "Initial assessment"),
                             ("Individual psychotherapy", "sessions", "Ongoing sessions (individual psychotherapy)"))
]

# Meet Your Therapist: the page on Omer's live site (Dec 24), word for word.
# Only the layout of "How my experience shapes the work" is ours.
ABOUT_HERO = """<header {chg} class="border-b border-line bg-paper"><div class="container-page grid items-center gap-8 py-10 about-hero md:py-14"><picture><source type="image/webp" srcSet="/images/omer-320.webp 320w, /images/omer.webp 640w" sizes="210px"/><img src="/images/omer.jpg" width="1200" height="1200" alt="Omer Berih, MSW, RSW, Registered Social Worker and psychotherapist in Ontario" class="mx-auto size-[200px] rounded-full border-2 border-[#d9cbb6] object-cover object-center"/></picture>
<div><h1 class="font-display text-4xl text-forest md:text-5xl">Meet Omer Berih</h1>
<p class="mt-3 text-ink-soft">Registered Social Worker and Psychotherapist</p>
<div class="mt-6 max-w-2xl space-y-4 text-ink-soft"><p>I am Omer Berih, a Registered Social Worker and psychotherapist based in Brampton, Ontario. I offer virtual therapy for adults, youth, and children across Ontario.</p>
<p>I hold a Master of Social Work and a Bachelor of Social Work (With Distinction) from Wilfrid Laurier University, and a Social Service Work diploma from Sheridan College. I am registered with the Ontario College of Social Workers and Social Service Workers (#862474).</p>
<p>My approach is strengths-based, culturally responsive, anti-oppressive, and trauma-informed. I am a Black Muslim therapist, and I work with people from many backgrounds.</p>
</div>
<div class="mt-7"><a class="btn btn-accent" href="https://thetherapyeffect.janeapp.com/">Book your free 15-minute call</a></div>
</div>
</div>
</header>"""
ABOUT_BEFORE = """<section {chg} class="bg-cream text-ink "><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest">Why I do this work</h2>
<div class="mt-4 max-w-3xl space-y-4 text-ink-soft"><p>I do this work because I like giving back, and I care about supporting people and communities in need. I know how hard it can be to open up, even to people you already know, when there is something you need to get off your chest.</p>
<p>I believe we all need support, and we all need someone we can trust. Life can be tough, and sometimes having someone ask if you are okay can make all the difference.</p>
<p>My background also means I can connect you with resources and refer you onward when that would help.</p>
</div>
</div>
</section>
<section class="bg-cream text-ink "><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest">Who I work with</h2>
<ul class="mt-4 about-list text-ink-soft"><li>Adults, youth, and children</li>
<li>Newcomers, refugees, and asylum seekers</li>
<li>Black, Indigenous, and racialized clients</li>
<li>People with disabilities and neurodivergent people, and their caregivers</li>
<li>Youth involved with the justice system</li>
<li>Students</li>
<li>Clients covered by the Interim Federal Health Program</li>
</ul>
</div>
</section>"""
EXPERIENCE = [
    ("Mental health and psychotherapy", "In clinical work, I support people as they explore their concerns, complete an assessment, name their goals, and shape a plan that fits them. The process is collaborative. Together we look at what brought you to therapy and what is helping as we go."),
    ("Disability, neurodiversity and accessibility", "Supporting people with developmental disabilities, mental health concerns, and complex support needs has shaped how I understand communication, accessibility, independence, and the barriers that systems create. Our conversations can include identity, self-advocacy, confidence, and getting around environments that are not always accessible."),
    ("University teaching and student wellbeing", "Teaching and supporting students at the university level has shown me how academic pressure, placements, and career decisions can sit alongside anxiety, self-doubt, burnout, and questions about the future."),
    ("Youth development and life transitions", "Through youth programming I have supported young people with confidence, relationships, identity, and community connection. I meet children and youth in ways that respect their age, voice, and circumstances."),
    ("Newcomer experiences and cultural adjustment", "Supporting immigrants and newcomers with employment planning and access to community resources has shown me that moving to a new country involves identity, belonging, family roles, separation, language, work, and unfamiliar systems, not only practical tasks. Cultural humility shapes these conversations."),
    ("Community work, research and social systems", "Community and research experience informs an anti-oppressive approach. Social conditions, inequality, discrimination, and access to resources shape people’s experiences. I consider personal concerns alongside those wider contexts, without reducing a person to a diagnosis or a single experience."),
    ("BIPOC communities and culturally responsive care", "I support people from Black, Indigenous, and other racialized communities. Therapy can be a welcoming space if you have experienced racism, discrimination, or cultural barriers. Culture, identity, and lived experience can influence mental health, and I offer respectful, culturally responsive, and non-judgmental support."),
]
ABOUT_AFTER = """<section {chg} class="bg-cream text-ink "><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest">My approach</h2>
<div class="mt-4 max-w-3xl space-y-4 text-ink-soft"><p>My approach is client-centred, strengths-based, trauma-informed, and culturally responsive. It is informed by anti-oppressive social work and by Afrocentric and decolonial perspectives. People’s experiences are shaped by more than individual thoughts or behaviours. Family, culture, identity, relationships, community, and broader systems all influence wellbeing.</p>
<p>I want you to have a space where you can speak openly, ask questions, give feedback, and work toward goals that matter to you, at a pace that fits your needs and circumstances.</p>
</div>
</div>
</section>
<section class="bg-paper text-ink "><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest">Education and registration</h2>
<ul class="mt-4 about-list text-ink-soft"><li>Master of Social Work (MSW), Wilfrid Laurier University</li>
<li>Bachelor of Social Work (BSW), With Distinction, Wilfrid Laurier University</li>
<li>Social Service Work Diploma, Sheridan College</li>
<li>Registered Social Worker (RSW), Ontario College of Social Workers and Social Service Workers, #862474</li>
</ul>
<h3 class="mt-8 font-display text-2xl text-forest">Additional training</h3>
<ul class="mt-4 about-list text-ink-soft"><li>Crisis Prevention Institute (CPI) Nonviolent Crisis Intervention</li>
<li>Understanding and Managing Aggressive Behaviour (UMAB)</li>
<li>CPR and First Aid</li>
<li>Indigenous Canada Certificate, University of Alberta</li>
<li>GTA Best Practices in Teaching Certificate</li>
</ul>
</div>
</section>
<section class="bg-cream text-ink "><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest">Where I practise</h2>
<p class="mt-4 max-w-3xl text-ink-soft">I am based in Brampton, Ontario. All sessions are virtual, for clients physically located in Ontario during the appointment.</p>
<div class="mt-8"><a class="btn btn-accent" href="https://thetherapyeffect.janeapp.com/">Book your free 15-minute call</a></div>
</div>
</section>"""
CHANGES_V2 += [
    {"page": "about", "label": "Meet Omer: his live introduction", "section_with": "I hold an MSW and a BSW from Wilfrid Laurier University", "html_new": ABOUT_HERO,
     "why": OMER + "."},
    {"page": "about", "label": "Meet Omer: why he does this work, who he works with, and his experience", "section_with": "How this experience informs the work",
     "html_new": ABOUT_BEFORE + '<section class="bg-paper text-ink"><div class="container-page about-experience py-10 md:py-14">'
                 '<h2 class="font-display text-3xl text-forest md:text-4xl">How my experience shapes the work</h2>'
                 + "".join('<article><h3 class="font-display text-2xl text-forest">%s</h3><p class="text-ink-soft">%s</p></article>' % t for t in EXPERIENCE) + '</div></section>',
     "why": OMER + ". His seven experience topics sit in rows with large titles, so people can scan for the ones that fit them."},
    {"page": "about", "label": "Meet Omer: approach, education, training and location", "section_with": "Therapeutic approach", "html_new": ABOUT_AFTER,
     "why": OMER + "."},
]

# Contact page: say what the booking buttons do; most people don't know what Jane is.
JANE_BUTTON = '<a class="btn btn-primary mt-5" href="https://thetherapyeffect.janeapp.com/"%s>%s</a>'
CHANGES_V2 += [
    {"page": "contact", "label": "Booking button: “%s”" % new, "html_find": before + "</p>" + JANE_BUTTON % ("", "Open Jane to book"),
     "html_new": before + "</p>" + JANE_BUTTON % (" {chg}", new), "why": "Says what the button does. Most people don’t know what Jane is."}
    for before, new in (("A fuller first clinical appointment after you decide to proceed.", "Book your assessment"),
                        ("New clients usually start with a consultation.", "Book a session"))
] + [
    {"page": "contact", "find": "Choosing a time opens The Therapy Effect’s Jane booking in this same tab. Jane does not allow its calendar to be placed inside another website, so the address will change to Jane while you book. Your appointment types, prices and availability stay exactly as they are in Jane.",
     "new": "You’ll pick your time on Jane, our secure booking page.", "why": "One plain sentence instead of three technical ones."},
]

# Forms go straight to the inbox through Formspree (the link is FORM_LINK, first line of code in site/site.js).
FORMSPREE = "The forms now send the message directly instead of opening the visitor’s email app."
CHANGES_V2 += [
    {"page": p, "find": "Email this inquiry", "new": "Send message", "why": FORMSPREE} for p in ("contact", "interpreter", "referrals")
] + [  # method=post: if the script ever fails to load, answers never end up in the web address
    {"page": p, "label": "Form: safer sending", "html_find": '<form class="rounded-card', "html_new": '<form method="post" class="rounded-card', "why": FORMSPREE}
    for p in ("contact", "interpreter", "referrals")
] + [
    {"page": "privacy", "label": "How form messages are sent", "html_find": "The inquiry form opens your own email app, addressed to",
     "html_new": "Messages from the inquiry forms are sent through Formspree, an outside form service that may handle them in the United States and other countries, and delivered by email to", "why": FORMSPREE},
    {"page": "privacy", "label": "Where form messages are kept", "html_find": "It does not store the message on this website.",
     "html_new": "Formspree keeps a copy until it is deleted. This website does not store the message.", "why": FORMSPREE},
]
