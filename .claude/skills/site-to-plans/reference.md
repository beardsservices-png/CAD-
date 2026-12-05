# Site to Plans: technical reference

The how-to behind `SKILL.md`. Brian doesn't need to read this; Claude does.

## Reaching the BHS app and Draft Studio

- BHS app: `https://bhsmobileapp-production.up.railway.app`. Draft Studio:
  `https://cad-production-1828.up.railway.app`.
- **Keys are saved once, on the cloud environment** (Brian's *FREE BUSINESS ENVIRONMENT*: "BHS app access
  key" and "Draft Studio projects password", sent automatically on requests to those hosts). A session in
  that environment needs nothing more: call the app without a token. Don't ask Brian for a key. If a
  request is refused, the session is probably in a different environment: tell him which environment has
  the keys (check with `get_environment`), rather than asking him to add them again.
- Useful reads:
  - `GET /api/search?q=<last name>&include_archived=1`: the customer and any estimate the app built from
    the lead.
  - `GET /api/leads/<id>/file`: texts, Betty's call summary, the draft.
  - `GET /api/filing-cabinet/<job_id>`: the job's lines (with ids), notes, files.

## Drawing format (Draft Studio)

Generate drawings with `scripts/cadjson.py`:

- Units are inches. In a plan, +y runs toward the front of the house (down the screen). In an elevation
  (`viewMode: "elevation"`), height goes up the screen, which in the file is negative y (`Drawing.up(h)`).
- Existing work: `existing=True` (locked, drawn faded, left out of the materials list).
- New work: a `label` (drives the materials list) and a `step` (build order).
- `height` and `elevation` on every shape so the 3D view is right.
- Polygons via `Drawing.poly` (it sets `closed: true`; without it sloped pieces vanish in 3D).
- Round pours (stepping stones, round pads) are `circle` shapes (two bounding-box corners). In a plan,
  stair stringers and rails drawn as `height: 0` lines keep 3D from showing the stairs as a solid block.
- Text size 5-7 at porch scale.
- **Sloped pieces in 3D (Dec 2026):** a `polygon` may carry `zs` and `hs`, one number per point: `zs` lifts
  that corner off the shape's `elevation`, `hs` is that corner's own thickness. That is how a rafter, a roof
  panel or a knee brace drawn in a plan (or a roof slope seen from the side) shows as a real slope instead of
  a block. If a point is added or removed by hand the arrays no longer match and the shape goes back to flat.
- **`skin: true`** on roof sheets and metal trim: the 3D view draws them after what they cover, so purlins
  don't paint through the roof.
- **Describe each piece once, draw every view from it.** `examples/build/firewood_shed.py` defines every
  board as a profile pushed along one axis and emits the plan, side and end from that, so all three views
  agree, each is a whole 3D model, and each Materials list is the full takeoff. Copy it for the next framed
  structure; the size constants sit at the top.

**Where a drawing goes:**

- Into Brian's **Projects** list (what he opens on his phone): `POST /api/drawings` with
  `{"name", "doc"}` returns the id. Later fixes go to the same entry with `PUT /api/drawings/<id>`, so an
  update replaces the drawing instead of adding a second copy.
- Into the app's **Examples** list (sample drawings anyone can open): save `examples/<slug>-<view>.json`
  and add an entry in `src/examples.js`. Customer names are fine there; addresses, phones and emails stay
  out, since sample drawings get opened and shared.

**Check it:** run Draft Studio locally with a scratch data folder and screenshot it:

```bash
cd /home/user/CAD- && (PORT=8099 DATA_DIR=<scratch>/cad-preview node server.js &) && sleep 1
node .claude/skills/site-to-plans/scripts/preview_example.mjs <example-id> <scratch>/<slug>
```

Look at both PNGs (2D and 3D). After pushing to `main`, read the deploy result
(`gh api repos/beardsservices-png/CAD-/commits/<sha>/status`), then open the live site and confirm the
change is there: a "success" status alone has been wrong before. A later "Deployment failed" on an older
commit can be Railway retiring it, so check which commit is actually live.

## Plan sheets (customer PDF)

`scripts/plansheet.py`: draw each sheet with its `Svg` class (same geometry as the drawing), then
`build(...)`. Pass a `legend` per sheet (the default legend is the Giles porch's). The oblique view is drawn
by hand in `Svg`: depth offset at 45 degrees, verticals plumb, horizontals level. The sheet carries the
customer's address, so build it in a scratch folder rather than a repo. It renders a PNG per sheet beside
the PDF: look at each one.

## Estimate in the app

- `POST /api/estimate/from-scope {"scope": "..."}` (read-only) maps a scope to price-book items. Use its
  catalog ids and units where they fit.
- New price-book item: `POST /api/catalog` (trade, subcategory, title, unit, price_low, price_high,
  description).
- `PUT /api/jobs/<id>/lines {"services": [...]}` takes the whole list: a line left out is deleted, so send
  each existing line back with its `id`. Give every labor line a `catalog_id`: the app turns an unlinked
  labor line into a new price-book item at whatever price it carries.
- Supplier lines (`service_type: "supplier"`): what the customer pays a supplier directly; shown under the
  total and kept out of Brian's totals and income.
- On the job: files `POST /api/jobs/<id>/files` (multipart `file` + `title`, or JSON `{url, title}`), a
  dated private note `POST /api/jobs/<id>/notes {text}`, next step `POST /api/jobs/<id>/next-step {text}`
  (200 characters). Check the customer's view with `GET /api/print/<id>`. Sending and "reviewed" are
  Brian's to mark.

## Concrete volume

Volume in cubic yards = sq.ft. x thickness in inches / 324 (3 1/2 in slab: sq.ft. / 92.6). A tall stoop is
often built over a core of compacted gravel or broken-up old steps; give both the solid and the cored
figure. Then add about half a yard (Brian's practice).

## Technical gotchas

- Headless Chromium won't fetch Google Fonts; `plansheet.py` inlines them.
- Screenshot the sheet elements, not a scrolled page: scroll captures come out half-drawn.
- A door swing is `Drawing._add("arc", [start, through, end], ...)`. Arcs drew the long way round until
  3 Nov 2026 (fixed in `src/geometry.js`); if one shows as three quarters of a circle again, that bug is back.
- Draft Studio prints every edge's length on every shape, so shapes stacked on the same outline (gravel
  base under a slab, an expansion strip on its edge) double the labels. Keep those in the notes or the
  elevation, and move text off the area labels at shape centers.
