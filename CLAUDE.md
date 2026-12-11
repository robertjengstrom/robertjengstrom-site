# robertjengstrom.com

Robert Engstrom's personal portfolio site, used for job applications (analytics + AI engineering roles).

## Stack
- One static page: `index.html` holds all markup, CSS and JS. No framework, no build step, no dependencies.
- Fonts: Google Fonts (Libre Caslon Text for headings, Hanken Grotesk for text).
- Hosting: static deploy from this repo's `main` branch. Every push deploys.
- Domain registered at Hostinger. DNS points to the host.

## Structure of index.html
Each section has its own `<style>` block right before its markup:
1. Header/nav (desktop links; under 760px a Menu button opens a dropdown, JS under `/* Mobile menu */`)
2. Hero: full-bleed illustration (`assets/hero.webp`, `hero-sm.webp`; made in ChatGPT) with a gold line chart traced along the ridgeline in an SVG that uses the image's own 1536x1024 coordinates (`preserveAspectRatio="xMidYMid slice"` matches the image's `object-fit:cover`). Ridge labels are the `N` array. If the image changes, re-trace the ridge points.
3. `#flow`: interactive "raw data to plain-English answer" demo. Stages are the `ST` array, connectors `W` (SVG wires drawn from element positions), sample questions `Q` (scripted DAX, result rows and answer; labelled as sample data). Auto-runs the first question when scrolled into view.
4. `#work`: what Robert does at work (four areas, each with an illustration made in ChatGPT, cropped to 2:1 as `assets/work-*.webp` (1120w plus a 640w `-sm`))
5. `#reports`: embedded Power BI publish-to-web reports (data in the `reports` array)
6. `#projects`: Settle showcase (artwork `assets/settle-hero.webp` + UI screenshot `assets/settle-ui.jpg`), then SummitView (`#summitview`, showcase image `assets/summitview-show*.webp` composed from screenshots of summitview.app), then the Ridgeline Cycle Co. bike shop (`#bikeshop`): a poster (captures `assets/bikeshop-store*.webp`) whose "Open the live store" button opens `/bikeshop/` in a new tab. It is not embedded: the simulation needs a full window. Project links open in a new tab.
7. `#about` (headshot `assets/robert.jpg`, a cartoon placeholder)
8. `#contact` (robert.j.engstrom@outlook.com)

Power BI report data lives in the `reports` JS array near the bottom.

## /bikeshop/
`bikeshop/index.html` is a separate, self-contained page: a simulated bike shop (Three.js r128 from cdnjs for the 3D store, plain JS for the simulation, SVG charts). Master data is the `SKU` and `REPS` arrays; `minute()` drives the simulation; `VIEWS` holds the drill-in panels. It has its own look (Barlow fonts) and is the one page allowed a dependency.

## Conventions
- Colors are CSS variables in `:root` using `light-dark()`. The page supports light and dark.
- Copy voice: plain, specific, first person, sentence case. No invented metrics or results.
- Keep it dependency-free unless there's a real reason.
- Check at 390px (phone) and 1200px (desktop) after layout changes.

## SEO and performance
- Share images: `og-card.jpg` (home: hero scene plus a sample dashboard and AI Q&A, built by `scripts/make_og.py`; give it a new filename when it changes, since apps cache previews by URL) and `bikeshop/og-image.jpg`, both 1200x630. Update `og:image` tags if renamed.
- Canonical host is `https://www.robertjengstrom.com/` (Vercel's primary domain). Person/WebSite JSON-LD sits in the `<head>` of index.html.
- `robots.txt`, `sitemap.xml` (update `lastmod` and add new pages), `404.html`.
- `vercel.json`: 7-day cache on `/assets/*` (give a changed image a new filename so visitors get it at once).
- The Power BI iframe only gets its `src` when `#reports` is within 600px of the screen (`pbiReady`).
- Vercel Web Analytics and Speed Insights: the two `/_vercel/.../script.js` tags before `</body>` on index.html and bikeshop/index.html. Both must also be switched on in the Vercel project (Analytics and Speed Insights tabs). No cookies, so no consent banner is needed.
