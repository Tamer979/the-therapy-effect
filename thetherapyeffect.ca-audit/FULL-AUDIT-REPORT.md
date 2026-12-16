# SEO & GEO audit: thetherapyeffect.ca (Dec 16, 2026)

## Executive verdict
The new site is technically clean (server-rendered, unique titles, valid structured data, full sitemap), but **search engines and AI assistants don't know who Omer is yet**: searching his name and practice returned nothing about him. **SEO Health Score: 71/100** for the new site before fixes, an **estimated ~83 with the site-v2 fixes** (estimate: re-measure after launch). Business type: virtual-only psychotherapy practice serving all of Ontario, with no public address.

**Single biggest lever:** become a recognised entity. Identical facts on Psychology Today and the directories, Person schema that links to them, and an `llms.txt`.

**Top 3 blockers:** (1) entity not recognised, (2) no share image and identical share titles on all pages, (3) keyword-stuffed and over-long titles.

## Coverage & data limitations
| Item | Status |
|---|---|
| New build (19 pages) | Checked from files with `page_checks.py` (the crawler refuses localhost) |
| Live site | Crawled: 12 of 16 pages reachable by links (4 orphans) |
| Sitemap | 19 URLs |
| Used | crawl_site, page_checks, agentic_check, WebSearch |
| Unavailable | Google Search Console, GA4, CrUX/PageSpeed (keyless quota exceeded), DataForSEO, Bing: **no traffic, speed or keyword-volume numbers** |

## Weighted score breakdown (new site, before fixes)
| Category | Weight | Score | Points | Takeaway |
|---|---|---|---|---|
| Technical SEO | 22 | 75 | 16.5 | Clean build; www 307 and thin headers on host; 5 orphan pages |
| Content Quality | 23 | 78 | 17.9 | Strong outcome copy and new concern pages; no named methods |
| On-Page SEO | 20 | 70 | 14.0 | 4 long titles; "Virtual Therapy Ontario" on 12 titles |
| Schema | 10 | 65 | 6.5 | Valid, but no credential, hours or profile links |
| Performance | 10 | 75 | 7.5 | *Inferred, not measured*; wrong image preloaded |
| AI Search Readiness | 10 | 45 | 4.5 | Not recognised by name; no llms.txt |
| Images | 5 | 80 | 4.0 | No share image anywhere |
| **Total** | 100 | | **70.9** | |

## Keyword opportunities (WebSearch; volumes not measured)
| Keyword | Opportunity | Why | Target |
|---|---|---|---|
| therapy with interpreter Ontario | High | Nobody in Ontario ranks with interpreter-supported therapy | /interpreter |
| Tigrinya therapist Ontario | High | Zero providers found | /interpreter |
| IFHP therapist Ontario | High | A few listings, mostly directories | /newcomers |
| Black Muslim therapist Ontario online | High | Directories plus a handful of competitors | /black-clients |
| anxiety therapy online Ontario | Medium | Crowded; new page built | /anxiety-therapy |
| burnout therapy Ontario | Medium | New page built | /burnout-therapy |
| online therapist Brampton evenings weekends | Medium | Directory-dominated | / (honest city page later) |

## Search & entity grounding check (WebSearch proxy, Dec 16)
| Query | Practice appeared? |
|---|---|
| The Therapy Effect Omer Berih therapist Ontario | **No** |
| Black Muslim therapist online Ontario | No (Psychology Today plus 4–5 competitors) |
| therapist with interpreter Tigrinya Arabic Ontario | No (and no provider offers Tigrinya) |
| therapist that accepts IFHP Ontario | No (about 5 competitors listed) |
| online therapist Brampton evenings weekends RSW | No (2 RSW competitors at $150) |
| virtual therapy Ontario anxiety free 15-min $120 | No |

Recheck: **Jan 15, 2027.**

## Fixes applied in the try-out build `site-v2/`
1. Search titles (≤60) and descriptions (≤160) rewritten for all 19 pages, search phrase first (`fixes/04-titles-and-descriptions.csv`).
2. Share previews: per-page og:title/description/url plus og:image on every page.
3. Structured data: OCSWSSW #862474, RSW credential, 7-day hours, price range, payment methods, links to Psychology Today, Heads Up Guys and Counselling Connections (`fixes/01-…jsonld`). Breadcrumbs on the 3 new pages.
4. Home: hero image preloaded; 9 KB avatar instead of 100 KB.
5. `/llms.txt` added (`fixes/03-llms.txt`).
6. Sitemap dates for all 19 pages.

**Result:** the skill's page checks went from **28 findings to 4**. The 4 left are 1 intentionally short landing page (/start) and 3 false positives from the checker reading only the form block on /referrals and /expect.

## Not fixable in the website files (see `fixes/05-copy-and-offsite.md`)
- Psychology Today profile: title, IFHP/interpreter line, and the "I also speak" field (**needs Omer to confirm**).
- Directory fact consistency; Google Business Profile eligibility for an online-only practice (**risk**).
- Host: www 301, security headers, submitting the sitemap to Google Search Console and Bing.
- 5 orphan pages: linking the niche pages was deferred by the owner.
