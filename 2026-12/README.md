# BatchData customer newsletter, December 2026: images and HTML (final r8)

- **`customerio-paste-ready.html`: paste this into the Customer.io code editor.** Table layout, inline CSS (plus a small head `<style>` for mobile stacking and Outlook resets), Outlook width lock, hidden preheader, `{% unsubscribe_url %}` in the footer, no external CSS or scripts. All images use absolute URLs: raw GitHub links in this folder, and the logo is Customer.io asset 39.
- The paste-ready file has a "View in browser" link to https://batchdata.io/newsletter/2026-12/. **The link works only after that web page is live.**
- `web/`: the web package for the issue page and the archive index. Start with `web/README.md`.
- `batchdata-newsletter-dec-2026-email.html`: the earlier reference email (same copy and layout; loads Roboto from Google Fonts). Kept for reference; use the paste-ready file to build.
- Hero: `batchdata-hero-parcel-boundaries.jpg`, 1200x600 JPG, used in the email. `hero-parcel-boundaries.png` is the 1200x600 PNG master.
- Use-case banner: `use-case-roofing-solar-banner.jpg` (1200x1000, 193 KB, near-lossless) is used in the email. `use-case-roofing-solar-banner.png` (570 KB) is the master.
- `tile-*.png`, `icon-*.png`, `case-study-accuracy-chart.png`, `did-you-know-batchrank-ranking.png`, `closing-shipped-coming-next-banner.png`: 2x PNGs. Display widths and alt text are in Jira ROPS-2195.
