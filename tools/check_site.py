"""Self-check for the built site. Run after apply_changes.py:  python -I tools/check_site.py"""
import html, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
site = root / "site"
pages = {p.relative_to(site).with_suffix("").as_posix(): p.read_text(encoding="utf-8")
         for p in site.rglob("*.html") if "before" not in p.parts and p.stem != "changes"}
text = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", "", s, flags=re.S))))
bad = []
for name, s in pages.items():
    for href in set(re.findall(r'(?:href|src)="(/[^"]*)"', s)):
        path, _, anchor = href.split("?")[0].partition("#")
        path = path.strip("/") or "index"
        if path not in pages and not (site / path).is_file():
            bad.append(f"{name}: broken link {href}")
        elif anchor and f'id="{anchor}"' not in pages.get(path, ""):
            bad.append(f"{name}: missing anchor {href}")
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        json.loads(j)
    for phrase in ("{chg}", "government-funded", "at no cost", "not guaranteed and must be requested"):
        if phrase in s:
            bad.append(f"{name}: found {phrase!r}")
    if s.count("<h1") != 1:
        bad.append(f"{name}: {s.count('<h1')} h1")
sitemap = {u.strip("/") or "index" for u in re.findall(r"<loc>https://thetherapyeffect.ca(/?[^<]*)</loc>", (site / "sitemap.xml").read_text(encoding="utf-8"))}
bad += [f"sitemap: {u} has no page" for u in sitemap - set(pages)]
services = json.loads((root / "tools" / "live_services.json").read_text(encoding="utf-8"))
bad += [f"sitemap: services/{d['slug']} missing" for d in services if f"services/{d['slug']}" not in sitemap]
for d in services:  # Omer's words are all on the page (IFHP has its own expanded text)
    t = text(pages["services/" + d["slug"]])
    if d["slug"] != "ifhp":
        bad += [f"{d['slug']}: missing {x[:50]!r}" for x in [d["h1"], d["intro"], d["who"], *d["show"], *d["help"], *sum(d["faq"], [])] if re.sub(r"\s+", " ", x) not in t]
form = re.search(r"<form.*?</form>", pages["interpreter"], re.S)[0]
appointments = re.findall(r"<option[^>]*>(.*?)</option>", re.search(r'<select name="category".*?</select>', form, re.S)[0])
assert appointments == ["Initial assessment (60 minutes)", "Individual psychotherapy (45 minutes)"], appointments
for p in ("contact", "referrals"):
    assert 'name="interpreter"' not in pages[p] and "Interpreter request<" not in pages[p], p
assert not bad, "\n".join(bad)
print(f"ok: {len(pages)} pages")
