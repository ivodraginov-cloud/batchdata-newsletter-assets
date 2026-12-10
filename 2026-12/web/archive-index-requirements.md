# /newsletter archive index: requirements

Source: newsletter spec §2.11 (web version and archive), §6.6 (web typography) and §1.4 (UTMs).

## What changes
- `https://batchdata.io/newsletter` stops showing "Coming soon" and becomes the archive index the day the December 2026 issue goes live (Mon Dec 14, 2026, before the Dec 15 send).
- Take the `noindex` off `/newsletter` at the same time. The issue page is `index, follow` too.
- The "Coming soon" text on the `/resources` Newsletter card changes as well. New text: "Read every issue of the BatchData newsletter." (Ivo to confirm.)

## Page content, top to bottom
1. **Header (proposed copy, Ivo to confirm):** eyebrow "The BatchData Newsletter", H1 "Every issue of the BatchData newsletter", lede "Each month, the BatchData team shows what it shipped and what it means for your business." (The lede is the existing approved site text with the "first edition" sentence dropped.)
2. **Issue list, newest first.** One entry per issue, each with:
   - **Month** (e.g. "December 2026"), shown as the eyebrow;
   - **Title** = the issue's H1 (for December: "What we shipped this year (and why it matters to you)");
   - **One-sentence hook** (for December, the preheader: "Parcel Boundaries nationwide, 156M+ permits, Buy Box and Reverse Skip Tracing, plus how our data stacked up in a five-provider test.");
   - **Link** to the issue page ("Read the issue →"), with the whole card clickable;
   - optionally the issue's hero image as a thumbnail, with its alt text.
   The data for each entry is in that issue's `archive-entry.json`.
3. **Signup module**, the same as on each issue page (see README "Signup module").
4. **Privacy link** next to the signup form.

No pagination until there are more than 12 issues. After that, show the latest 12 and add "Older issues" pages, or one page per year.

## Look (spec §6.6)
- Site scale: body 18px/25.2px `#35393b`, navy `#1e316c` headings, the site content width.
- Eyebrows: 13–14px, 700, uppercase, letter-spacing 0.08em, `#1066a5`.
- Alternate tint `#f3f9fd` and white bands, starting with tint after the header. Cards on tint bands are white, with a 1px `#e2e8f0` border and a 12–16px radius.
- Buttons: pill, 14px 700 uppercase, white on `#bc3c55`.

## SEO
- Title (proposed): "The BatchData Newsletter: every issue". Meta description: "Each month, the BatchData team shows what it shipped and what it means for your business. Read every issue." Canonical `https://batchdata.io/newsletter`.
- JSON-LD: `CollectionPage` with an `ItemList` of the issues, newest first.
- Put `/newsletter` and each issue URL in the sitemap. Send them to IndexNow after the deploy, as is done today.

## UTMs
- Links from the index or an issue page to other batchdata.io pages: `utm_source=newsletter&utm_medium=web&utm_campaign=bd-newsletter-YYYY-MM&utm_content=<section slug>`.
- Signup submissions record `utm_source=newsletter_archive`, `utm_campaign` = the issue's campaign (or `bd-newsletter-archive` on the index), and `utm_content=index-signup` or `issue-signup`.
- Check with the lead-attribution work (MW-353/354) that UTMs on internal links don't overwrite a visitor's real source. If they would, drop the UTMs from internal links and keep them on the signup only.

## Each new month (repeatable)
1. Marketing delivers a package in the assets repo at `YYYY-MM/web/`: `issue.md`, `issue.html`, `meta.json`, `archive-entry.json` and `images/`.
2. The website team publishes the issue at `/newsletter/YYYY-MM/` and adds its entry to the top of the index. Every older issue stays live at its URL and is never changed after it is sent.
3. On each issue page, link to the previous issue ("Previous issue: <Month>"), and add a link from the previous issue to the new one.
4. The issue goes live by the Monday before the send. Ivo approves the production deploy.
5. Checks: the issue URL returns 200, the index lists it first, the canonical and OG tags are right, it is in the sitemap, the signup works, and there's no horizontal scroll at 390px.
