"""Build grok-handoff.zip: the complete finished site, ready to publish as it is (no rebuild, no framework).
The pages minus our demo bits, plus only the styles, script and images they use.
Run after apply_changes.py:  python -I tools/grok_handoff.py
"""
import json, pathlib, re, shutil, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
site, out = root / "site", root / "grok-handoff"
PAGES = [p for p in sorted(site.rglob("*.html")) if "before" not in p.parts and p.stem != "changes"]
ROOT_FILES = ["robots.txt", "sitemap.xml", "llms.txt", "og.jpg"]


def clean_page(s):
    """The finished page minus our demo-only bits (Show changes button, highlight markers)."""
    s = re.sub(r'<style>html\.show-changes.*?</script>', "", s, flags=re.S)
    s = re.sub(r'<span data-chg="[^"]*"(?: id="chg-[^"]*")?>([^<]*)</span>', r"\1", s)
    s = re.sub(r' (?:data-chg="[^"]*"|id="chg-[^"]*")', "", s)
    for bad in ("data-chg", "chg-toggle", "show-changes", "/before/"):
        assert bad not in s, bad  # self-check: no demo leftovers reach Grok
    return s


def main():
    shutil.rmtree(out, ignore_errors=True)
    files = set(ROOT_FILES)
    for p in PAGES:
        s = clean_page(p.read_text(encoding="utf-8"))
        for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            json.loads(j)  # self-check: structured data still valid
        files.update(re.findall(r'(?<=[" ])/([\w./-]+\.(?:css|js|png|jpg|webp))(?=[" ])', s))
        to = out / p.relative_to(site)
        to.parent.mkdir(parents=True, exist_ok=True)
        to.write_text(s, encoding="utf-8")
    for f in files:
        (out / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(site / f, out / f)
    zip_path = root / "grok-handoff.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(out))
    n = len(zipfile.ZipFile(zip_path).namelist())
    assert n == len(PAGES) + len(files), n
    print(f"{zip_path.name}: {n} files")
    if "xoewponk" in (out / "site.js").read_text(encoding="utf-8"):
        print("WARNING: forms still use the TEST Formspree link. Put Omer's link in site/site.js before he publishes.")


if __name__ == "__main__":
    main()
