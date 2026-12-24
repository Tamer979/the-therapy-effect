"""Rebuild site/ from original/, apply tools/changes.py, and build the demo pages:
  site/before/*.html  the untouched site (for side-by-side)
  site/changes.html   every change: before, after, why, and a side-by-side viewer
Run:  python -I tools/apply_changes.py        (v1 -> site/)
      python -I tools/apply_changes.py v2     (v1 + tools/changes_v2.py -> site-v2/, site/ untouched)
"""
import html, json, os, re, runpy, pathlib, shutil, sys
from collections import defaultdict

root = pathlib.Path(__file__).resolve().parent.parent
V2 = "v2" in sys.argv[1:]
site = root / ("site-v2" if V2 else "site")
if V2:  # start from v1's static files (images, site.css, site.js), never touching site/
    shutil.copytree(root / "site", site, dirs_exist_ok=True, ignore=shutil.ignore_patterns("before", "changes.html"))
os.environ["SITE_OUT"] = str(site)
runpy.run_path(str(root / "tools" / "make_static.py"))  # fresh HTML from original/
CHANGES = runpy.run_path(str(root / "tools" / "changes.py"))["CHANGES"]
# Version 2 was approved (Dec 16), so its changes are now part of the main build.
# To go back to the old version 1: see README ("Undo version 2").
_v2 = runpy.run_path(str(root / "tools" / "changes_v2.py"))
CHANGES = CHANGES + _v2["CHANGES_V2"]
NEW_PAGES = _v2["NEW_PAGES"]

PAGES = ["index", "about", "services", "fees", "expect", "faq", "contact", "interpreter", "referrals",
         "resources", "privacy", "start", "black-clients", "newcomers", "mens-therapy", "job-loss-stress"]
PAGE_LINK = re.compile(r'href="/(%s)?(#[^"]*)?"' % "|".join(p for p in PAGES if p != "index"))

def norm(t):
    t = html.unescape(t)
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("—", "-"), ("–", "-")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()

docs = {p: (site / f"{p}.html").read_text(encoding="utf-8") for p in PAGES}

# 1. untouched copy for side-by-side, with its own links kept inside /before/
(site / "before").mkdir(exist_ok=True)
for p, s in docs.items():
    s = PAGE_LINK.sub(lambda m: f'href="/before/{m.group(1) or ""}{m.group(2) or ""}"', s)
    s = s.replace('content="index, follow"', 'content="noindex"')
    (site / "before" / f"{p}.html").write_text(s, encoding="utf-8")

# 2. apply changes
log = []
for n, c in enumerate(CHANGES, 1):
    targets = PAGES if c["page"] == "*" else [c["page"]]
    hits, before_raw = 0, None
    mark = f'data-chg="{n}"'
    for p in targets:
        s = docs[p]
        first = [True]
        if "find" in c:
            want = norm(c["find"])
            def sub(m):
                global hits, before_raw
                if norm(m.group(2)) != want:
                    return m.group(0)
                hits += 1
                before_raw = before_raw or html.unescape(m.group(2)).strip()
                anchor = f' id="chg-{n}"' if first[0] else ""
                first[0] = False
                return f'>{m.group(1)}<span {mark}{anchor}>{c["new"]}</span>{m.group(3)}<'
            s = re.sub(r">(\s*)([^<>]+?)(\s*)<", sub, s)
            if before_raw:  # keep JSON-LD (schema / FAQ markup) in step with the visible text
                old_j, new_j = json.dumps(before_raw, ensure_ascii=False)[1:-1], json.dumps(norm(c["new"]).replace("'", "’"), ensure_ascii=False)[1:-1]
                s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',
                           lambda m: m.group(1) + m.group(2).replace(old_j, new_j) + m.group(3), s, flags=re.S)
        elif "section_with" in c:  # replace (or remove) the whole <section> or <header> whose text contains this
            want = norm(c["section_with"])
            def secsub(m):
                global hits, before_raw
                if want not in norm(re.sub(r"<[^>]+>", " ", m.group(0))):
                    return m.group(0)
                hits += 1
                before_raw = before_raw or norm(re.sub(r"<[^>]+>", " ", m.group(0)))[:240] + "…"
                return c["html_new"].replace("{chg}", f'{mark} id="chg-{n}"', 1).replace("{chg}", mark)
            s = re.sub(r"<(section|header)\b[^>]*>.*?</\1>", secsub, s, flags=re.S)
        else:
            k = s.count(c["html_find"])
            hits += k
            if k:
                s = s.replace(c["html_find"], c["html_new"].replace("{chg}", f'{mark} id="chg-{n}"', 1).replace("{chg}", mark))
        docs[p] = s
    assert hits, f"change {n} not found on {c['page']}: {(c.get('find') or c.get('section_with') or c['html_find'])[:80]}"
    log.append({"n": n, "page": c["page"], "hits": hits, "label": c.get("label"),
                "before": before_raw or c.get("find") or "", "after": c.get("new", ""), "why": c["why"],
                "highlight": "find" in c or "{chg}" in c.get("html_new", "")})

# v2: brand-new pages, built in the shell of an existing landing page
for np in NEW_PAGES:
    s = docs["newcomers"]
    s = re.sub(r"<title>.*?</title>", f"<title>{np['title']}</title>", s)
    s = re.sub(r'name="description" content="[^"]*"', f'name="description" content="{np["description"]}"', s)
    s = s.replace('href="https://thetherapyeffect.ca/newcomers"', f'href="https://thetherapyeffect.ca/{np["slug"]}"')
    s = re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*?"@type":\s*"(?:FAQPage|BreadcrumbList)".*?</script>', "", s, flags=re.S)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in np["faq"]]}
    body = np["body"].replace("{chg}", f'data-chg="new-{np["slug"]}"')
    s, k = re.subn(r'(<div id="main" class="flex-1">).*?(</div><footer)', lambda m: m.group(1) + body + m.group(2), s, count=1, flags=re.S)
    assert k == 1, np["slug"]
    s = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + "</script></head>", 1)
    docs[np["slug"]] = s
    PAGES.append(np["slug"])
    log.append({"n": len(log) + 1, "page": np["slug"], "hits": 1, "label": f"New page: /{np['slug']}", "before": "", "after": "",
                "why": np["why"], "highlight": False})
if NEW_PAGES:  # list the new pages in the sitemap
    sm = (root / "original" / "sitemap.xml").read_text(encoding="utf-8")  # start fresh so removed pages drop out
    add = "".join(f"  <url><loc>https://thetherapyeffect.ca/{np['slug']}</loc></url>\n" for np in NEW_PAGES if np["slug"] not in sm)
    (site / "sitemap.xml").write_text(sm.replace("</urlset>", add + "</urlset>"), encoding="utf-8")

# pages that Omer's own service pages replace
for p in _v2["REPLACED_PAGES"]:
    del docs[p]
    PAGES.remove(p)
    (site / f"{p}.html").unlink()
    sm = (site / "sitemap.xml").read_text(encoding="utf-8")
    (site / "sitemap.xml").write_text(re.sub(rf"\s*<url>\s*<loc>https://thetherapyeffect.ca/{p}</loc>.*?</url>", "", sm, flags=re.S), encoding="utf-8")
log = [e for e in log if e["page"] not in _v2["REPLACED_PAGES"]]

# SEO/GEO audit fixes, approved Dec 16 (backup of the site before them: site-pre-seo-backup/)
runpy.run_path(str(root / "tools" / "seo_v2.py"))["apply"](docs, site, log)

# GEO fixes, approved Dec 16 (the site before them is on git branch `pre-geo`)
runpy.run_path(str(root / "tools" / "geo_v2.py"))["apply"](docs, site, log)

# demo-only: "Show changes" toggle (remove before going live)
TOGGLE = ('<style>html.show-changes span[data-chg]{background:#fff1a8;color:#1d2a24!important;box-shadow:0 0 0 3px #f5c400;border-radius:6px}html.show-changes :not(span)[data-chg]{outline:4px dashed #f5c400;outline-offset:-4px}'
          '#chg-toggle{position:fixed;left:12px;bottom:84px;z-index:60;background:#1f3d32;color:#fff;border-radius:999px;padding:8px 14px;font:600 13px system-ui;border:0;cursor:pointer}</style>'
          '<button id="chg-toggle" type="button">Show changes</button>'
          '<script>(function(){var b=document.getElementById("chg-toggle"),h=document.documentElement;'
          'function set(on){h.classList.toggle("show-changes",on);b.textContent=on?"Hide changes":"Show changes";localStorage.chg=on?"1":""}'
          'set(localStorage.chg==="1"||location.search.indexOf("changes")>-1);b.onclick=function(){set(!h.classList.contains("show-changes"))}})()</script>')
(site / "services").mkdir(exist_ok=True)
for p, s in docs.items():
    (site / f"{p}.html").write_text(s.replace("</body>", TOGGLE + "</body>"), encoding="utf-8")

# 3. changes.html
by_page = defaultdict(list)
for e in log:
    by_page[e["page"]].append(e)
names = {"*": "Every page", "index": "Home"}
E = html.escape
cards = []
for p in ["index", "*"] + [x for x in PAGES if x != "index"]:
    if p not in by_page:
        continue
    url = "/" if p in ("index", "*") else f"/{p}"
    cards.append(f'<h2 id="page-{p}">{E(names.get(p, p.replace("-", " ").title()))} <small>{len(by_page[p])} changes · <a href="{url}?changes" target="_blank">open page with highlights ↗</a></small></h2>')
    for e in by_page[p]:
        link = f'{url}?changes#chg-{e["n"]}' if e["highlight"] else f"{url}?changes"
        body = (f'<div class="ba"><div class="b"><b>Before</b>{E(e["before"])}</div><div class="a"><b>After</b>{E(e["after"])}</div></div>'
                if e["after"] else f'<div class="ba"><div class="a"><b>{E(e["label"] or "Change")}</b>Added or updated (see the page)</div></div>')
        cards.append(f'<article><header><span class="n">#{e["n"]}</span><a href="{link}" target="_blank">see it on the page ↗</a></header>{body}<p class="why">Why: {E(e["why"])}</p></article>')
opts = "".join(f'<option value="{p}">{E(names.get(p, p.replace("-", " ").title()))}</option>' for p in PAGES)
(site / "changes.html").write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Website changes: The Therapy Effect</title><style>
body{{margin:0;font:16px/1.5 system-ui,sans-serif;color:#1d2a24;background:#f7f3ec}} main{{max-width:1100px;margin:auto;padding:24px}}
h1{{font-size:30px;margin:8px 0}} h2{{margin:40px 0 12px;font-size:22px;color:#1f3d32}} h2 small{{font-size:14px;font-weight:400;color:#5b6b63}}
.lede{{color:#4b5a52}} .stats{{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0}} .stats div{{background:#fff;border:1px solid #e3dccf;border-radius:12px;padding:10px 16px}}
.stats b{{display:block;font-size:24px;color:#1f3d32}} nav a{{margin-right:10px;font-size:14px}}
article{{background:#fff;border:1px solid #e3dccf;border-radius:14px;padding:16px;margin:12px 0}} article header{{display:flex;justify-content:space-between;font-size:14px}}
.n{{font-weight:700;color:#b5562b}} .ba{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:8px}} .ba b{{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px}}
.b{{background:#fbeeee;border-radius:10px;padding:10px;color:#7a4b4b;text-decoration:line-through;text-decoration-color:#d9a3a3}} .b b{{text-decoration:none}}
.a{{background:#ecf6ef;border-radius:10px;padding:10px}} .why{{margin:10px 0 0;font-size:14px;color:#4b5a52}}
.cmp{{background:#fff;border:1px solid #e3dccf;border-radius:14px;padding:12px}} .cmp .row{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.cmp iframe{{width:100%;height:640px;border:1px solid #e3dccf;border-radius:10px;background:#fff}} .cmp label{{font-weight:600}}
@media(max-width:800px){{.ba,.cmp .row{{grid-template-columns:1fr}}}}</style></head><body><main>
<p class="lede">Demo for Omer · prepared {__import__("datetime").date.today():%B %d, %Y}</p>
<h1>What we changed on thetherapyeffect.ca{" (version 2)" if V2 else ""}</h1>
<p class="lede">Two goals: <b>talk about the outcome people want, not the process</b>, and <b>show up for searches across Ontario</b> (Toronto, the GTA, Hamilton, Ottawa and more). Nothing here is live yet.</p>
<div class="stats"><div><b>{len(log)}</b>changes</div><div><b>{len(by_page) - (1 if "*" in by_page else 0)}</b>pages edited</div><div><b>{sum(1 for e in log if "Outcome" in e["why"])}</b>outcome rewrites</div><div><b>40</b>Ontario places named</div></div>
<section class="cmp"><label>Side by side: <select id="pg">{opts}</select></label>
<div class="row"><div><b>Before</b><iframe id="fb" src="/before/index"></iframe></div><div><b>After</b> (changes highlighted)<iframe id="fa" src="/?changes"></iframe></div></div></section>
<nav>{"".join(f'<a href="#page-{p}">{E(names.get(p, p.replace("-", " ").title()))}</a>' for p in by_page)}</nav>
{"".join(cards)}
<script>document.getElementById('pg').onchange=function(e){{var p=e.target.value==='index'?'':e.target.value;document.getElementById('fb').src='/before/'+(p||'index');document.getElementById('fa').src='/'+p+'?changes'}}</script>
</main></body></html>""", encoding="utf-8")
print(f"applied {len(log)} changes -> {site.name}/")
