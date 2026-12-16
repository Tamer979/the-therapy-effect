# Action plan: thetherapyeffect.ca SEO & GEO

## Quick wins (days 1–7)
| # | Task | Priority | Surface | Effort | Depends on | Verify | Leading indicator |
|---|---|---|---|---|---|---|---|
| 1 | Approve `site-v2/` SEO fixes (titles, share tags, schema, llms.txt, sitemap dates, preload) | High | Codebase | Low | Your OK | `page_checks` shows ≤4 findings | – |
| 2 | Psychology Today: title "Registered Social Worker", IFHP and interpreters in the first lines, fix the "I also speak" field | High | Off-site | Low | Omer | Profile text | Profile views and contacts |
| 3 | Same facts on Heads Up Guys, Counselling Connections, BMHC | High | Off-site | Low | Omer | Side-by-side check | Name searches return his profiles |
| 4 | Decide on linking the 5 orphan pages | Medium | Codebase | Low | Your call | Crawl reaches 19/19 | – |

## Strategic investments (weeks 2–8)
| # | Task | Priority | Surface | Effort | Depends on | Verify | Leading indicator |
|---|---|---|---|---|---|---|---|
| 5 | Go live; submit the sitemap to Google Search Console and Bing Webmaster | High | Hosting | Low | Site launch | All 19 URLs indexed | Impressions in GSC |
| 6 | www → 301; add security headers; serve /llms.txt | Medium | Hosting | Low | Host access | `curl -I` | – |
| 7 | Check Google Business Profile eligibility (online-only) | Medium | Off-site | Low | Omer | Google rules | No suspension |
| 8 | Language pages for Tigrinya, Arabic, Amharic, Farsi (no competition found) | High | Codebase | Medium | Professional translation | Pages indexed | Language queries |
| 9 | Name his methods on the concern pages | Medium | Codebase | Low | Omer | On-page | – |
| 10 | Connect a Google API key and run a real speed test | Low | Tooling | Low | Key | PSI mobile | LCP under 2.5 s |

## 30-day recheck (Jan 15, 2027)
- Re-run the 6 grounding queries in `FULL-AUDIT-REPORT.md`. **Success:** the practice appears for the brand query and at least 1 language/IFHP query.
- Rich Results Test on `/` and `/about`: Person and ProfessionalService with no errors.
- `curl -I https://www.thetherapyeffect.ca/` returns 301/308.
- Search Console: all 19 sitemap URLs indexed.
