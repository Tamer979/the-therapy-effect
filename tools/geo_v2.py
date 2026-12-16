"""GEO (AI search) fixes from GEO-ANALYSIS.md. Try-out only:
    python -I tools/apply_changes.py v2  -> site-v2/
Facts only from the existing site. No hidden text, no instructions aimed at AI.
Called by apply_changes.py as apply(docs, site, log).
"""
import json, re

SITE = "https://thetherapyeffect.ca"
BYLINE = ('<p class="mt-3 text-sm text-muted">By Omer Berih, MSW, RSW · Registered Social Worker, '
          'OCSWSSW #862474 · Updated December 2026</p>')
BYLINE_PAGES = ["anxiety-therapy", "depression-therapy", "burnout-therapy", "interpreter", "newcomers", "services",
                "faq", "fees", "black-clients", "mens-therapy", "job-loss-stress"]

FACTS = ("Sessions are by video, 45 minutes for $119.99, 7 days a week from 8 a.m. to 10 p.m. ET. "
         "You start with a free 15-minute call, then a 60-minute first appointment ($199.99). "
         "No doctor’s referral or diagnosis is needed, and work benefit plans such as Sun Life, "
         "Medavie Blue Cross and TELUS eClaims may cover it.")
ANSWERS = {  # one self-contained, quotable answer near the top of each page
    "anxiety-therapy": ("Can online therapy help with anxiety in Ontario?",
                        "It can. At The Therapy Effect, Omer Berih, MSW, RSW, a Registered Social Worker, offers online anxiety therapy for adults, youth and children anywhere in Ontario. " + FACTS),
    "depression-therapy": ("Can online therapy help with low mood and depression in Ontario?",
                           "It can. At The Therapy Effect, Omer Berih, MSW, RSW, a Registered Social Worker, offers online therapy for low mood and depression for adults, youth and children anywhere in Ontario. " + FACTS),
    "burnout-therapy": ("Can online therapy help with burnout and stress in Ontario?",
                        "It can. At The Therapy Effect, Omer Berih, MSW, RSW, a Registered Social Worker, offers online therapy for burnout and stress anywhere in Ontario, including evenings and weekends. " + FACTS),
    "interpreter": ("Can I get therapy in Ontario with an interpreter?",
                    "Yes. The Therapy Effect offers interpreter-supported online therapy anywhere in Ontario with Omer Berih, MSW, RSW. "
                    "You speak in your own language, including Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa or Yoruba, and an interpreter joins your video session. "
                    "The interpreter fee is $24.99 per paid session, and the free 15-minute call stays free. "
                    "Refugee claimants and protected persons with IFHP coverage can get therapy through the program. Ask before you book so availability can be confirmed."),
}
QUESTION_HEADS = {  # headings phrased the way people ask
    "anxiety-therapy": [("How it can show up", "What does anxiety feel like?"), ("What we work toward", "How can therapy help?"), ("The practical details", "What does it cost, and when can I book?")],
    "depression-therapy": [("How it can show up", "What does low mood feel like?"), ("What we work toward", "How can therapy help?"), ("The practical details", "What does it cost, and when can I book?")],
    "burnout-therapy": [("How it can show up", "What does burnout feel like?"), ("What we work toward", "How can therapy help?"), ("The practical details", "What does it cost, and when can I book?")],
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
    for page in BYLINE_PAGES:
        s = docs[page]
        i = s.find("</h1>")
        assert i != -1, page
        s = s[:i + 5] + BYLINE + s[i + 5:]
        title = re.search(r"<title>(.*?)</title>", s).group(1)
        webpage = {"@context": "https://schema.org", "@type": "WebPage", "url": f"{SITE}/{page}", "name": title,
                   "dateModified": "2026-12-16", "author": {"@id": f"{SITE}/#omer"}, "isPartOf": {"@id": f"{SITE}/#website"}}
        s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(webpage, ensure_ascii=False) + "</script></head>", 1)
        docs[page] = s
    for page, (q, a) in ANSWERS.items():
        docs[page] = _after_main_hero(docs[page], _answer_section(q, a))
    for page, pairs in QUESTION_HEADS.items():
        for old, new in pairs:
            assert docs[page].count(f">{old}</h2>") == 1, (page, old)
            docs[page] = docs[page].replace(f">{old}</h2>", f">{new}</h2>")
    # home: name the practice in the first words, next to the search phrase
    h, k = re.subn(r'(<p class="text-xs font-semibold tracking-\[0\.18em\] text-rust uppercase"[^>]*>)Online therapy in Ontario',
                   r"\1The Therapy Effect · Online therapy in Ontario", docs["index"], count=1)
    assert k == 1
    docs["index"] = h

    for label, why in [
        ("GEO · Author and date on 11 pages", "Each topic page now says who wrote it (Omer Berih, MSW, RSW, OCSWSSW #862474) and when it was updated, both visibly and in structured data. AI assistants and Google weigh who is behind health content."),
        ("GEO · Quotable answer near the top of 4 pages", "Anxiety, low mood, burnout and interpreter pages open with one self-contained question and answer that an AI assistant can quote whole: who, where, price, hours, coverage. Facts only from the site."),
        ("GEO · Question headings on the 3 concern pages", "“What does anxiety feel like?” instead of “How it can show up”, which matches how people ask ChatGPT and Google."),
        ("GEO · Practice name in the home page’s first line", "The label above the headline now reads “The Therapy Effect · Online therapy in Ontario”, so the brand and the search phrase sit together at the top."),
    ]:
        log.append({"n": len(log) + 1, "page": "*", "hits": 1, "label": label, "before": "", "after": "", "why": "GEO: " + why, "highlight": False})
