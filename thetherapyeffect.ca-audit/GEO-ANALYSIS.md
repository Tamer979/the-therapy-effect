# GEO / AI search analysis: thetherapyeffect.ca (Dec 16, 2026)

> Google's own position: optimizing for AI search is still SEO. These findings are SEO fundamentals applied to AI answers (Google AI Overviews and AI Mode, ChatGPT, Perplexity, Copilot).

## GEO readiness score: 60/100 now → about 70/100 with the try-out fixes
*A heuristic checklist score, not a predicted citation rate.*

| Area (weight) | Now | With fixes | Why |
|---|---|---|---|
| Citability (25) | 50 | 72 | No quotable answer near the top → added on 4 pages |
| Structure (20) | 70 | 80 | Clean headings and FAQs; few question headings → added on 3 pages |
| Multi-modal (15) | 40 | 40 | Photos only; no video or diagrams |
| Authority & brand (20) | 45 | 60 | No author or date on pages (added); weak off-site presence; contradictions on Psychology Today |
| Technical access (20) | 90 | 90 | Server-rendered; all AI crawlers allowed |

## Platform readiness (qualitative, not measured with an AI-visibility tool)
- **Google AI Overviews / AI Mode:** these cite pages that already rank. The site isn't indexed under its new titles yet, so the first step is going live and Search Console.
- **ChatGPT:** leans on Wikipedia and well-known directories. Psychology Today is Omer's strongest asset, so its facts must match the site.
- **Perplexity:** leans on community sites (Reddit and forums). Omer has no presence there yet.
- **Copilot:** uses the Bing index. Submit the sitemap to Bing Webmaster Tools.

## Search & entity grounding check (WebSearch proxy, Dec 16; recheck Jan 15, 2027)
0 of 6 queries surfaced the practice, including the brand query "The Therapy Effect Omer Berih therapist Ontario". Full table in `FULL-AUDIT-REPORT.md`. *Point-in-time snapshot; answers vary by model and session.*

## AI crawler access (robots.txt: `User-agent: *  Allow: /`, no named groups)
| Crawler | Governs | Status |
|---|---|---|
| Googlebot | Google Search, AI Overviews, AI Mode | Allowed |
| Google-Extended | Gemini/Vertex training & grounding (not Search) | Allowed |
| OAI-SearchBot | ChatGPT Search citations | Allowed |
| GPTBot | OpenAI training only | Allowed |
| Claude-SearchBot | Claude search citations | Allowed |
| ClaudeBot | Anthropic training only | Allowed |
| PerplexityBot | Perplexity search | Allowed |
| Applebot / Applebot-Extended | Siri/Spotlight / Apple AI training | Allowed |
| CCBot | Common Crawl training | Allowed |

All search crawlers can reach every page. Whether to block the training-only crawlers is Omer's choice; it doesn't affect AI search visibility.

## llms.txt
Present in the new build. **Google says it does not help or hurt Search or AI Overviews.** Some other AI tools may read it, so it's harmless but not a ranking lever. *(Correction to my earlier wording, which overstated it.)*

## Off-site entity consistency
| Profile | Links to site | Name | Facts vs website |
|---|---|---|---|
| Psychology Today | Yes ("My website") | Exact | **Contradicts the site** (see below) |
| Heads Up Guys | Yes | Exact | Aligned ("founder of The Therapy Effect", across Ontario, MSW from Laurier) |
| Counselling Connections | Unknown | – | **Couldn't load** (profile renders empty to fetchers); check by hand |
| Black Mental Health Canada | Site links only to their home page | – | No profile URL known |

**Psychology Today contradictions** (AI assistants read both and get mixed signals):
1. **Phone:** PT shows (365) 354-8843; the site shows (437) 545-1397. *PT often assigns its own forwarding number. Confirm, and if so it's fine, but mention the main number in the text.*
2. **Sliding scale:** PT says one is available; the site says nothing, and the owner has said prices are fixed. **Decide and make both match.**
3. **Trauma/PTSD:** a *top specialty* on PT, while the site's Resources page says "I do not present trauma or PTSD treatment as a specialty". **Make them match.**
4. ~~Reply time~~: "1–2 business days" is Psychology Today's generic form text. No action.
5. ~~Title~~: keep "Clinical Social Work/Therapist" (PT's category label; MSW, RSW shown beside it).
6. **"I also speak":** Arabic, Farsi, Hausa, Tigrinya, Yoruba and Hindi. If those are through interpreters, move them out of that field and describe interpreter support in the text.

## Passage-level citability (new build)
| Page | Quotable answer in first ~100 words | Question headings | Author/date |
|---|---|---|---|
| Home | Partly (brand not in first 60 words) → fixed | 2 of 14 | – |
| Anxiety / Low mood / Burnout | No → **added** | 1 of 25 → 4 | No → **added** |
| Interpreter | No → **added** (the biggest open query: nobody covers Tigrinya or interpreters) | 0 → 1 | No → **added** |
| FAQ | Yes (18+ Q&As with FAQPage schema) | – | No → **added** |

## Server-side rendering
Pass: every page is static HTML, and the live site shows 846 words without JavaScript.

## Top 5 highest-impact changes
1. **Fix the Psychology Today contradictions** (above). Highest impact, because it's the source AI assistants trust most here.
2. **Go live, then submit to Google Search Console and Bing.** AI Overviews and Copilot can only cite indexed pages.
3. **Apply the try-out GEO fixes:** quotable answers, author and date, question headings.
4. **Own the "therapy with an interpreter in Ontario" answer.** Later: one short page per top language (Tigrinya, Arabic, Amharic, Farsi), professionally translated.
5. **Earn mentions:** settlement agencies, community organizations, mosques and Black-community directories linking to the site or naming the practice. Brand mentions correlate more with AI visibility than backlinks do (Ahrefs, 2025).

## Schema recommendations
Done: Person with credential, registration and sameAs; ProfessionalService with hours and prices; FAQPage; BreadcrumbList; WebPage with author and dateModified *(try-out)*. Next: add the Black Mental Health Canada and Counselling Connections profile URLs to `sameAs` once confirmed.

## Content reformatting (applied in the try-out)
- "How it can show up" → "What does anxiety feel like?" (and the same for low mood and burnout)
- "What we work toward" → "How can therapy help?"
- "The practical details" → "What does it cost, and when can I book?"
