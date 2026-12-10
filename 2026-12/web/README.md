# BatchData newsletter, December 2026: web package

The December 2026 issue for its page on the site, **https://batchdata.io/newsletter/2026-12/**. Publish it by **Mon Dec 14, 2026**; the email goes out Dec 15 or 16. A production deploy needs Ivo's approval.

## Files
| File | What it is |
|---|---|
| `issue.html` | The issue as plain, semantic HTML: header, main, sections, article cards, lists. The head has the title, meta description, canonical URL, OG/Twitter tags and Article JSON-LD. `issue.css` is only there for previewing; the site should use its own components. |
| `issue.md` | The same issue in Markdown, with front matter: title, description, canonical, published, og_image. |
| `meta.json` | Title tag, H1, meta description, canonical, OG image, publish date, UTM rule, the list of web wording changes, what was left out, and the signup copy. |
| `archive-entry.json` | This issue's card on the archive index: month, title, hook, URL, date and image. |
| `archive-index-requirements.md` | How `/newsletter` changes from "Coming soon" to the archive index, and the monthly routine. |
| `images/` | All 14 images used on the page. The same files are on GitHub raw at `https://raw.githubusercontent.com/ivodraginov-cloud/batchdata-newsletter-assets/main/2026-12/web/images/<file>`. |
| `preview/` | Screenshots at 1280px and 390px. |
| `make_web.py` | The script that builds the package from the r8 source copy (`build/copy.py`). |

## Key facts
- **Canonical:** `https://batchdata.io/newsletter/2026-12/`
- **Title tag:** "December 2026: What we shipped this year | BatchData Newsletter"
- **H1:** "What we shipped this year (and why it matters to you)" (the email subject)
- **Meta description and archive hook:** "Parcel Boundaries nationwide, 156M+ permits, Buy Box and Reverse Skip Tracing, plus how our data stacked up in a five-provider test." (the email preheader)
- **OG image:** `images/batchdata-hero-parcel-boundaries.jpg`, 1200x600. Its alt text is the hero alt text.
- **Published:** 2026-12-14. The email sends 2026-12-15.

## Copy
The text is the r8 email word for word, in the same section order: opening, hero, featured releases, case study, use case, quick hits, did you know, closing. A script compared the page text with `customerio-paste-ready.html` line by line. The only differences are these.

**Changed for the web** (two lines; Ivo to approve):
1. Did you know, step 1: "Reply to this email to add BatchRank…" became "**Contact us** to add BatchRank…". "Contact us" links to /contact-us.
2. Closing: "Want any of this on your account? Reply to this email and we'll help you set it up." became "…? **Contact us** and we'll help you set it up."

**Left out because they only apply to email:** the unsubscribe and manage-preferences link, "You are receiving this because…", the mailing-address line and the hidden preheader. The page header and the site footer cover these.

**Added for the web:** the header (series name, the H1 and the date), the signup module, the privacy link and "See all issues →".

## Links and UTMs
On the page, every link that the email tags with UTMs has the same parameters, except `utm_medium=web` instead of `email`. That follows spec §1.4: same campaign `bd-newsletter-2026-12`, same `utm_content` per section. The "See all our releases" link to the help center has no UTMs in the email, so it has none here.

## Signup module
- **Copy:** heading "Get the BatchData newsletter"; text "Each month, the BatchData team shows what it shipped and what it means for your business." (the approved line on today's /newsletter page); a "Work email" field; a "Subscribe" button; and "We use your email only to send the newsletter. See our privacy policy." with a link to https://batchdata.io/privacy-policy.
- **Form:** one required email field and nothing else. The site has no newsletter signup form yet, so the form in `issue.html` has no `action`. The website team picks the endpoint.
- **Where signups go:** the form should add or update the person in Customer.io and subscribe them to the newsletter, without loading a third-party script on the page. A newsletter subscriber is not a sales lead, so don't send them to the sales lead flow. Record `utm_source=newsletter_archive` and `utm_campaign=bd-newsletter-2026-12`. The form should show a thank-you message and handle errors without leaving the page.
- The signup flow is also tracked in ROPS-2160 "NewsLetter Signup".

## Images
GitHub raw URLs are fine for a preview. For production, copy `images/` into the site's uploads, for example `public/wp-content/uploads/2026/12/newsletter/`, and point the page at those URLs. Set width and height and lazy loading below the fold. Keep the alt text exactly as given.
