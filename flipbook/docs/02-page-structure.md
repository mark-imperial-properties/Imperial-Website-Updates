# 2 · Page structure

## How pages become a book

- A spec builds a Python list `pages` of HTML strings. **Index 0 is the cover; the last is the back cover.**
- `assemble()` pairs them into leaves: page 0 + page 1 form leaf 0 (front/back), 2 + 3 form leaf 1, and so on.
  So the page count must be even — if it's odd, a quote page is inserted before the last spread.
- On desktop the reader sees spreads: **left = odd page, right = even page** (01–02, 03–04 …).
  The cover and back cover sit alone. On phones it shows one page at a time.
- Consequence: a `pano()` spread must start on an **odd** page number so both halves face each other.
  Check the page numbers in the comments of your spec.
- Placeholders filled during assembly: `%%N%%` page number, `%%FOLIO%%` footer text,
  `%%TOC%%` contents list (from every page with `section=`).

## Standard running order (target 20–30 pages)

| Page | Content | Builder |
|------|---------|---------|
| 00 | **Cover** — cover photo, logo, "Est. 1985 · Mallorca", kicker, headline (line 2 in gold italics), ref line, optional "Prepared for" | inline HTML (`pg cover`) |
| 01 | **Contents** — auto-built chapter list; note on AI-furnished photos if relevant | inline HTML (`pg txt toc`) |
| 02 | **Intro** — label, heading, italic lead, 2 paragraphs, 4 key figures | `text_page()` + `figures()` |
| 03–04 | **Opening spread** — best ⤢ photo across both pages + area panel | `pano()` |
| 05 → n | **Body** in Mark's pick order: photo pages alternating with text/grid pages; film or 3D tour early | see table below |
| n-1 | **Location** (optional) — distances list | `text_page()` + `kv()` |
| n | **Key Facts** — facts table, feature chips, legal small print | inline HTML (`pg txt facts`) |
| n+1 | **Arrange a Viewing** — photo, buying panel, WhatsApp / call / email / listing buttons | inline HTML (`pg viewing`) |
| last | **Back cover** — logo, both offices, phones, web, languages, registration | `BACK_COVER` |

## Page types (all in `engine/lib.py`)

| Builder | What it makes | Use for |
|---------|---------------|---------|
| `full(key, label, title, pos, where, section, extra)` | Full-bleed photo with gradient and caption (bottom-left, or `where="br"`). No label = photo only. | Hero photos; carries a panel via `extra` |
| `pano(key, label, title, section, extra)` | **Returns two pages**: one photo spread across a spread. Add with `pages += pano(...)` | ⤢ spread picks |
| `text_page(label, heading, body, extra, lead, section, fine, more)` | Cream text page: small label, serif heading, gold rule, optional italic lead, paragraphs, extras, optional link + source line | Intro, chapters, location |
| `stack_page(label, heading, body, a, b)` | Two photos stacked (41% + 28% of the height), short text underneath | Pairs: kitchen + dining |
| `grid_page(label, heading, [(key, caption)…])` | 2×2 photo grid (3 photos: first one spans the top row) | Bedrooms, bathrooms, interiors |
| `plan_page([(key, caption)…], label, heading, section, extra)` | Floor plans on white, contained (not cropped), quality 80 | Floor plans |
| `film_page(poster, vimeo_id, label, title, duration, pos)` | Poster photo + "Watch with sound" button; opens Vimeo over the book | Listing films |
| `tour_page(poster, model_id, label, title, note, pos)` | Poster photo + "Start the 3D tour" button; opens Matterport over the book | Matterport tours |
| `quote_page(text, by, bg)` | Dark page, large gold quote mark, italic quote | Auto-filler for odd page counts |
| `stat_page(...)`, `standouts_page(items)`, `bars(...)` | Dark infographic pages: big gold numbers, numbered standout points, ranking bars | Optional extras |

Inside text pages (`extra=`):

| Helper | Makes |
|--------|-------|
| `figures([(value, label)…])` | Row of big serif figures with small caps labels (2–4 items) |
| `inset(key, caption)` | Photo that fills the remaining space, with caption |
| `pair(inset(...), inset(...))` | Two insets side by side |
| `kv([(label, value)…])` | Two-column list (distances, areas) |
| `ticks([...])` | Bullet list with gold dashes |

## Pull-out panels (`CARDS` in `lib.py`)

Small dark glass boxes on photo pages: label, one big gold fact, one or two lines, a blog link
and/or source. Placed with `extra=C("key", "tl")` (top-left) or `"tr"` (top-right).

| Key | Big fact | Placement in examples |
|-----|----------|-----------------------|
| `area` | area name (`area_big`) + `area_text` | opening spread |
| `island` | 2,756 h of sunshine | early photo page |
| `access` | ≈ 2 h from European capitals | living photo |
| `safety` | 27th of 163 (Global Peace Index) | architecture/views photo |
| `family` | 19 international schools | bedrooms photo |
| `market` | €15–25k per m² | interiors photo — **prime homes only** |
| `buying` | Open to all | viewing page |

Only keys listed in the spec's `sections` are shown; `C()` returns nothing for the rest.

## Photo positioning

`pos="40% 50%"` sets the CSS background position (x y) — move the crop left/right to keep the
subject clear of captions and panels. Spreads always use the photo's full width.

## Off-market version

`build(offmarket=True, prepared_for="…")` changes: kicker → "Private & Confidential · Off-Market",
footer and toolbar → "Private & Confidential", viewing text asks for confidentiality, the public
listing link is removed, "Prepared for …" appears on the cover.
