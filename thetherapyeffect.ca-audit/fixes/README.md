# Fix kit: thetherapyeffect.ca (Dec 16, 2026)

Files 01, 03 and 04 are **already applied in the try-out build `site-v2/`** (run `python -I tools/apply_changes.py v2`). They're here as standalone copies for the live site.

| File | What | Where it goes | Ready |
|---|---|---|---|
| `01-person-and-practice-schema.jsonld` | Person + practice structured data with registration #862474, RSW credential, hours, prices, directory profiles | `<script type="application/ld+json">` in every page's head (replaces the existing graph) | Yes |
| `03-llms.txt` | Plain summary for AI assistants | Site root: `/llms.txt` | Yes |
| `04-titles-and-descriptions.csv` | New search titles and descriptions for all 19 pages | Each page's `<title>` and meta description | Yes |
| `05-copy-and-offsite.md` | Psychology Today, directories, Google Business Profile, hosting | Off-site accounts | Needs Omer |

## TO CONFIRM (before going live)
1. Whether the languages in his Psychology Today "I also speak" field are his own or interpreter-supported.
2. Whether his Google Business Profile is eligible as an online-only practice.
3. Whether he has a Black Mental Health Canada profile page and/or a Sun Life Lumino Health listing.
4. Which named methods he uses (CBT and so on). They would strengthen the concern pages and his profiles.

## Verify after deploying
- Paste a page URL into Google's Rich Results Test. The Person and ProfessionalService entries should show with no errors.
- Paste the home URL into a share-preview checker (or a Slack/WhatsApp message). It should show the share image and the page's own title.
- Visit https://thetherapyeffect.ca/llms.txt. It should load as text.
