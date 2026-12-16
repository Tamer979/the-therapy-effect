# thetherapyeffect.ca audit (2026-12-15)

**Business:** solo virtual practice. Omer Berih, MSW, RSW, serves all of Ontario. Psychology Today lists him in Brampton.
**Stack:** Grok App Builder (TanStack Start/React), hosted on Vercel behind Cloudflare, booking through Jane App.
**Verdict:** The technical SEO basics are better than most therapist sites: server-rendered HTML, a unique title on every page, canonicals, a sitemap and JSON-LD. The weak spots are **discoverability** (hidden pages, no local or modality keywords), **AI-answer readiness**, and a **design that buries the two best trust signals**: Omer's face and the clear pricing.

---

## 1. Critical (fix first)

| # | Issue | Evidence | Fix |
|---|---|---|---|
| 1 | **4 landing pages are orphaned** | `/black-clients`, `/newcomers`, `/mens-therapy`, `/job-loss-stress` (and `/start`) appear in the sitemap but **0 pages link to them**. | Link them from Services and the home "Areas of focus" cards. These are the best niche-ranking pages on the site. |
| 2 | **Social share image points at the wrong domain** | `og:image` = `https://thetherapyeffect.grok.me/og.jpg` on all 16 pages | Change it to `https://thetherapyeffect.ca/og.jpg`. |
| 3 | **Every page shares the same og:title** ("The Therapy Effect") and has no og:description per page | All 16 pages | Generate it per page from `<title>` and the meta description. |
| 4 | **LCP preload is wrong** | `<link rel="preload" as="image" href="/images/omer.jpg">` is a 100 KB, 900×1200 JPG shown at **56 px**. The real hero image isn't preloaded. | Use `omer-320.webp` for the avatar and preload `hero-800.webp`. |
| 5 | **www redirect is temporary** | `www.thetherapyeffect.ca` returns **307** | Change it to 301/308 in Vercel/Cloudflare. |

## 2. SEO

**Keywords and copy**
- **No location words.** "Brampton", "Mississauga", "Toronto", "GTA" and "Peel" never appear in the page copy. A virtual practice can still say "virtual therapy for clients in Brampton, Mississauga, Toronto and across Ontario". That's how people search.
- **No modalities named.** "CBT", "DBT", "EMDR", "solution-focused" and "narrative" appear nowhere. People and AI tools search "CBT therapist Ontario". List only what Omer is actually trained in.
- **Titles and descriptions read keyword-stuffed.** "Virtual Therapy Ontario" is pasted into almost every title, and several descriptions say "for virtual therapy Ontario" (ungrammatical). Rewrite them for humans. Example: `Anxiety Therapy Online in Ontario | Omer Berih, MSW, RSW`.
- **Vague H1s:** "Take the first step" (Contact), "Meet Omer" (About), "What to expect", "Your language should not be a barrier…". Put the topic in each H1.
- **Thin pages:** `/start` is 117 words; Contact, Expect and Privacy are around 300. Services is a single page with 12 anchors. Split the top 4 (anxiety, depression, trauma, child/youth) into their own pages of at least 600 words.
- **No content engine.** Resources is a single page. A few local, question-shaped articles would compound ("How much does therapy cost in Ontario?", "Does OHIP cover therapy?", "RSW vs RP: what's the difference?").

**Local**
- The Google Business Profile is linked through a `share.google` short link. Use the real Maps URL and add it to `sameAs`.
- Make the NAP identical everywhere: Psychology Today says Brampton, the site says only "Ontario".

**Technical**
- 450 KB of JS ships to render a brochure site. Cloudflare email obfuscation hides the email from crawlers and LLMs. The breadcrumb schema only ever lists "Home".

## 3. GEO (getting cited by ChatGPT, Perplexity, Google AI Overviews)

AI engines quote pages that state facts plainly, in one place, with an entity they can verify.

- **Add `/llms.txt`** (it currently returns 404). It should be a plain-text summary covering who, where, services, fees, insurance, languages, hours and the booking link.
- **Add a "Quick facts" block** to the home and About pages, written as plain statements: "Omer Berih is a Registered Social Worker (OCSWSSW #______) offering virtual psychotherapy across Ontario. Initial assessment $199.99 (60 min); sessions $119.99 (45 min); free 15-minute consult; 7 days, 8 a.m.–10 p.m. ET." LLMs lift sentences like these verbatim.
- **Surface the registration number.** It's on the About page (OCSWSSW #862474) but nowhere else. Put it in the footer and the schema. It's the strongest trust and verification signal, for people and for AI engines.
- **Schema upgrades:** Person gets `hasCredential` (OCSWSSW), `identifier` (reg #) and `sameAs` (Psychology Today, Heads Up Guys, Counselling Connections). The practice gets `priceRange`, `openingHoursSpecification`, `availableLanguage`/`knowsLanguage` (interpreter languages), and real `price`/`priceCurrency` on each Offer. Write a per-page `Service` schema on service pages.
- The FAQ page already has FAQPage schema. Google no longer shows FAQ rich results for most sites, but AI engines still read it, so keep it.
- **Directories are part of GEO.** Psychology Today, Heads Up Guys and Black Mental Health Canada are exactly the sources LLMs cite. Make their bios match the site word for word on fees, languages and specialties.

## 4. Design and conversion

- **Hide the trust signal and you lose it.** Omer's photo is a 56 px avatar next to an eyebrow label, and the hero image is a generic empty sunlit room. In therapy, the therapist's face is the conversion. Make Omer the hero image.
- **The hero is a wall of text:** H1, tagline, sub-tagline, 2 paragraphs and a callout before any button. Cut it to H1 + one line + CTA, and move the rest down.
- **Pricing is a strength and it's buried.** Transparent fees, a free consult, evening and weekend hours, insurance and IFHP all sit in the middle of the page. Put them in one scannable strip right under the hero.
- **12 identical cards** in "Areas of focus" make no hierarchy. Feature 4, link to the rest, and link the niche landing pages.
- **CTA overload on desktop.** The header button, a sticky bottom bar and in-page buttons all say "Book a free 15-minute consultation". Show the sticky bar on mobile only.
- **The mobile nav** wraps 8 pills over 3 lines. Use a proper stacked menu.
- **The tone is defensive.** "A specific outcome is not guaranteed", "no timeline is promised" and "Legal advice is not provided" appear in nearly every service description. Keep the needed disclaimers once (FAQ/Privacy) and write the services warmly.
- The footer line "Registered Social Worker services are not the same as services from a Registered Psychotherapist" undercuts him. Check whether it's actually required, and if so explain it positively in the FAQ ("RSWs are regulated to provide psychotherapy in Ontario and receipts are accepted by most insurers").

## 5. Things to confirm with Omer before changing

- Exactly which modalities he's trained in (registration #862474 is already on the About page).
- Which cities and neighbourhoods to name, and whether the Brampton address is public.
- Whether the College's advertising rules allow client testimonials. Social work regulators generally restrict them, so don't add reviews without checking.
- Ownership of the Grok project, Vercel and Cloudflare, so changes can ship. Alternatively, the static `site/` folder can be hosted as-is.

## Suggested order for the demo

1. Quick wins (1–5 above): about an hour, invisible but real.
2. Redesign the home page around Omer's face, a facts strip, 4 featured services and one CTA.
3. Link the orphan pages, rewrite titles and H1s, and add llms.txt and the schema upgrades.
4. Split out the top 4 service pages and write 3 cornerstone articles.
