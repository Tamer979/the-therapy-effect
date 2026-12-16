# Off-site fixes (need Omer or account access)

These can't be done in the website files. They're listed in priority order.

## 1. Psychology Today profile (highest impact: it's the #1 source Google and AI assistants show for Ontario therapists)
- **Title:** keep "Clinical Social Work/Therapist". It's Psychology Today's category label, and "MSW, RSW" shows next to it.
- **Listing name:** add a niche, e.g. "Omer Berih: Online Therapy in Your Language".
- **Opening paragraph:** say **IFHP accepted** and **interpreters available** in the first two lines. None of the 26 competitor profiles we checked mention either.
- **"I also speak" field:** it lists Arabic, Farsi, Hausa, Tigrinya, Yoruba and Hindi. ⚠️ **TO CONFIRM:** if these are through interpreters, remove them from that field and say "interpreter-supported sessions in…" in the text instead. As it stands it may misstate his services.
- **Website link:** point to https://thetherapyeffect.ca/ (not a booking link).
- **Same facts as the site:** $119.99 per 45 minutes, $199.99 first appointment, 7 days 8 a.m. to 10 p.m.

## 2. Heads Up Guys, Counselling Connections, Black Mental Health Canada
- Make the name, credential, prices, hours and website link match the site exactly. Consistent facts across sites is what lets AI assistants trust and repeat them.
- ⚠️ **TO CONFIRM:** whether he has an actual profile page on Black Mental Health Canada (the site only links to their home page). If so, link to the profile itself.

## 3. Google Business Profile
- ⚠️ **TO CONFIRM / risk:** Google's rules say businesses must meet customers in person to have a profile; **online-only services generally aren't eligible.** His profile could be suspended. Check how it's set up (service-area business, no public address) before promoting it further.

## 4. Sun Life Lumino Health (directory for Sun Life members)
- ⚠️ **TO CONFIRM:** if he's listed there, link it. Atria shows its Lumino badge. If not listed, it's worth applying since he direct-bills Sun Life.

## 5. Hosting (needs Vercel / Cloudflare access)
- `www.thetherapyeffect.ca` returns a **temporary (307)** redirect. Make it permanent (301/308).
- Add the basic security headers: `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, and a Content Security Policy. Only HTTPS enforcement (HSTS) is set today.
- Serve `/llms.txt` (file `03-llms.txt`) at the site root.
- After launch: submit the sitemap in **Google Search Console** and **Bing Webmaster Tools** (Bing feeds Microsoft Copilot).

## 6. Psychology Today contradictions found in the GEO check (Dec 16)
- **Phone** (365) 354-8843 on PT vs (437) 545-1397 on the site. Probably PT's forwarding number; confirm.
- **Sliding scale** offered on PT, not on the site. Decide one answer and use it in both places.
- **Trauma/PTSD** is a PT *top specialty*, but the site says it isn't presented as a specialty. Make them match.
- ~~Reply time~~: "1–2 business days" is Psychology Today's own form text, not Omer's. No action.
