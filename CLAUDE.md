# robertjengstrom.com

Robert Engstrom's personal portfolio site, used for job applications (analytics + AI engineering roles).

## Stack
- One static page: `index.html` holds all markup, CSS and JS. No framework, no build step, no dependencies.
- Fonts: Google Fonts (Libre Caslon Text for headings, Hanken Grotesk for text).
- Hosting: static deploy from this repo's `main` branch. Every push deploys.
- Domain registered at Hostinger. DNS points to the host.

## Structure of index.html
Each section has its own `<style>` block right before its markup:
1. Header/nav
2. Hero + model-view diagram (SVG drawn by JS in `#fig`, data in `T` and `E`)
3. `#work`: what Robert does at work (four areas)
4. `#reports`: embedded Power BI publish-to-web reports (data in the `reports` array)
5. `#projects`: featured projects (`featured` array) and smaller builds (`more` array)
6. `#about`
7. `#contact`

Project and report content lives in the JS arrays near the bottom. Edit those arrays, not the HTML, to add or change projects.

## Conventions
- Colors are CSS variables in `:root` using `light-dark()`. The page supports light and dark.
- Copy voice: plain, specific, first person, sentence case. No invented metrics or results.
- Keep it dependency-free unless there's a real reason.
- Check at 390px (phone) and 1200px (desktop) after layout changes.
