# Before/after page comparison

Checks that a change leaves every page the same: titles, meta tags, canonical
links, structured data, headings, text, links, images, audio and the rendered
pixels. Used for the framework upgrade in 12/2026. Run it before merging
anything that touches the article template, shared layout or dependencies.

1. Build and serve the reference (usually `main`) and the changed branch on
   two ports: `npm run build && PORT=5330 node build` and `PORT=5331 node build`.
2. Snapshot both:
   `python3 scripts/compare/snapshot.py http://localhost:5330 /tmp/snap/base`
   `python3 scripts/compare/snapshot.py http://localhost:5331 /tmp/snap/new`
3. Compare HTML: `python3 scripts/compare/compare_html.py /tmp/snap/base /tmp/snap/new`
4. Screenshot both at desktop and phone widths (uses installed Chrome):
   `node scripts/compare/screenshots.cjs http://localhost:5330 /tmp/snap/shot_base /tmp/snap/base/_index.json`
   `node scripts/compare/screenshots.cjs http://localhost:5331 /tmp/snap/shot_new /tmp/snap/base/_index.json`
5. Compare pixels (needs Pillow): `python3 scripts/compare/compare_screenshots.py /tmp/snap/shot_base /tmp/snap/shot_new`

The HTML comparison alone is not enough. It passed while the article
stylesheet was missing and while one article broke in the browser; the
screenshots caught both.
