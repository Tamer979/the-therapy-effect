"""Turn the raw mirror in ../original into an editable static copy in ../site.
Strips the React/Grok/Cloudflare runtime so the HTML files are the source of truth."""
import os, re, shutil, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
src = root / "original"
dst = pathlib.Path(os.environ.get("SITE_OUT") or root / "site")  # v2 builds into site-v2/
EMAIL = "info@thetherapyeffect.ca"

def clean(html: str) -> str:
    # drop every script except JSON-LD structured data
    html = re.sub(r'<script(?![^>]*application/ld\+json)[^>]*>.*?</script>', '', html, flags=re.S)
    # drop Grok builder meta/manifest and JS preloads
    html = re.sub(r'<(meta|link)[^>]*(grok|x:creator|modulepreload)[^>]*/?>', '', html)
    # Cloudflare-obfuscated email -> plain mailto
    html = re.sub(r'href="/cdn-cgi/l/email-protection#[^"]*"', f'href="mailto:{EMAIL}"', html)
    html = re.sub(r'<a href="/cdn-cgi/l/email-protection" class="__cf_email__"[^>]*>.*?</a>', f'<a href="mailto:{EMAIL}">{EMAIL}</a>', html, flags=re.S)
    html = re.sub(r'<span class="__cf_email__"[^>]*>.*?</span>', EMAIL, html, flags=re.S)
    html = html.replace('<!-- -->', '').replace('<!--$-->', '').replace('<!--/$-->', '')
    # mobile menu target + tiny replacement script for menu and mailto forms
    html = html.replace('class="container-page hidden flex-wrap', 'id="site-menu" class="container-page hidden flex-wrap', 1)
    html = html.replace('</body>', '<script src="/site.js" defer></script></body>')
    for k in ("__cf_email__", "index-_fuvAslt"):
        i = html.find(k)
        assert i < 0, html[max(0, i-200):i+80]
    return html

for f in src.glob("*.html"):
    (dst / f.name).write_text(clean(f.read_text(encoding="utf-8")), encoding="utf-8")
for d in ("assets", "cdn-cgi", "__grok"):
    shutil.rmtree(dst / d, ignore_errors=True)
(dst / "assets").mkdir(exist_ok=True)
shutil.copy(src / "assets" / "styles-gVotxKoG.css", dst / "assets")
print("ok")
