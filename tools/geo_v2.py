"""GEO (AI search) fixes from GEO-ANALYSIS.md. Try-out only:
    python -I tools/apply_changes.py v2  -> site-v2/
Facts only from the existing site. No hidden text, no instructions aimed at AI.
Called by apply_changes.py as apply(docs, site, log).
"""
import json, re

SITE = "https://thetherapyeffect.ca"
BYLINE = ('<p class="mt-3 text-sm text-muted">By Omer Berih, MSW, RSW · Registered Social Worker, '
          'OCSWSSW #862474 · Updated December 2026</p>')
BYLINE_PAGES = ["interpreter", "services", "faq", "fees", "mens-therapy", "job-loss-stress"]  # plus every services/ page

ANSWERS = {  # one self-contained, quotable answer near the top of each page
    "interpreter": ("Can I get therapy in Ontario with an interpreter?",
                    "Yes. The Therapy Effect offers interpreter-supported online therapy anywhere in Ontario with Omer Berih, MSW, RSW. "
                    "You speak in your own language, including Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa or Yoruba, and an interpreter joins your video session. "
                    "The interpreter fee is $24.99 per paid session, and interpreters are for the initial assessment and individual psychotherapy, not the free 15-minute call. "
                    "People with IFHP coverage can get therapy with no out-of-pocket cost, with a referral and approval from the program. Ask before you book so availability can be confirmed."),
}

def _answer_section(q, a):
    return ('<section class="bg-paper" data-chg="geo-answer"><div class="container-page py-8">'
            '<div class="max-w-3xl rounded-card border border-line bg-cream p-6">'
            f'<h2 class="font-display text-2xl text-forest">{q}</h2><p class="mt-3 text-ink-soft">{a}</p></div></div></section>')


def _after_main_hero(s, insert):
    """Insert right after the page's own hero (the first </header> or </section> after the <h1>)."""
    i = s.find("<h1")
    ends = [j for j in (s.find("</header>", i), s.find("</section>", i)) if j != -1]
    assert i != -1 and ends, "no hero"
    j = min(ends)
    j = s.find(">", j) + 1
    return s[:j] + insert + s[j:]


def apply(docs, site, log):
    for page in BYLINE_PAGES + [p for p in docs if p.startswith("services/")]:
        s = docs[page]
        i = s.find("</h1>")
        assert i != -1, page
        s = s[:i + 5] + BYLINE + s[i + 5:]
        title = re.search(r"<title>(.*?)</title>", s).group(1)
        webpage = {"@context": "https://schema.org", "@type": "WebPage", "url": f"{SITE}/{page}", "name": title,
                   "dateModified": "2026-12-24", "author": {"@id": f"{SITE}/#omer"}, "isPartOf": {"@id": f"{SITE}/#website"}}
        s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(webpage, ensure_ascii=False) + "</script></head>", 1)
        docs[page] = s
    for page, (q, a) in ANSWERS.items():
        docs[page] = _after_main_hero(docs[page], _answer_section(q, a))
    for label, why in [
        ("GEO · Author and date on every topic page", "Each topic page now says who wrote it (Omer Berih, MSW, RSW, OCSWSSW #862474) and when it was updated, both visibly and in structured data. AI assistants and Google weigh who is behind health content."),
        ("GEO · Quotable answer near the top of the interpreter page", "It opens with one self-contained question and answer that an AI assistant can quote whole: who, where, price, coverage. Facts only from the site."),
    ]:
        log.append({"n": len(log) + 1, "page": "*", "hits": 1, "label": label, "before": "", "after": "", "why": "GEO: " + why, "highlight": False})
