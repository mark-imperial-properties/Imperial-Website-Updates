# 1 · Step-by-step: making a property flipbook

Folder layout the scripts expect (paths are relative to the kit folder):

```
engine/        lib.py, template.html, picker.py, fetch_listing.py, fonts/, src/logo.svg
properties/    one spec per property: ip2_XXXXX.py
src_XXXXX/     that property's photos: p01.jpg, p02.jpg ... (gallery order)
out/           finished books and pick lists
```

---

## Step 0 · One-time setup

1. Install Python 3 and Pillow: `pip install pillow`.
2. Fonts and logo are already in `engine/`. If they are ever missing, run `bash engine/setup.sh`
   (needs Node/npm and curl).

## Step 1 · Intake — what to collect for every new property

| # | Ask for | Notes |
|---|---------|-------|
| 1 | **Listing link** | Public listing on imperial-properties.com. For off-market homes, a RealtyWare `?a=` preview link. |
| 2 | **Photo picks** | From the pick list (Step 3). First pick = cover unless one is starred. ⤢ = two-page spread. Use only the picked photos. |
| 3 | **Headline & standout points** | Ask fresh every time. "(keep current)" = use the pick-list title and the listing's own strong points. |
| 4 | **Film / 3D tour** | Vimeo film → `film_page()`. Matterport tour → `tour_page()`. Ask which photo sits behind the play button (default: a strong picked photo). |
| 5 | **Floor plans** | They are gallery images on the listing. Use `plan_page()` if they were picked. |
| 6 | **Panels & delivery** | Which pull-out panels (area, island, access, safety, family, market, buying); public or off-market; "Prepared for" name; language. |
| 7 | **Flags** | Check for out-of-date, inconsistent or sensitive listing details (see Step 6). |

## Step 2 · Get the photos and listing data

```bash
python3 engine/fetch_listing.py "LISTING_URL" src_XXXXX
```

- Saves every gallery photo in order as `p01.jpg, p02.jpg ...` at 1920px where available
  (the script rewrites the RealtyWare image hash; see `docs/04-sources.md`).
- Writes `src_XXXXX/listing.json` with the title, description, image URLs and any
  Matterport / Vimeo IDs it finds in the page.
- Photos it reports as "small" (under 1200px) should not be used as full pages or spreads —
  use them as insets or grid cells.
- Vimeo often isn't visible in the page source: check the listing in a browser for a film.

## Step 3 · Send Mark the pick list

```bash
python3 engine/picker.py IP2-XXXXX "Working headline" src_XXXXX out/IP2-XXXXX-picklist.html
```

Send `out/IP2-XXXXX-picklist.html`. Mark opens it, clicks photos in the order he wants,
stars a cover, marks spreads, fills in headline / standout points / sections / off-market /
"Prepared for" / language, and presses **Copy**. He pastes back a block like:

```
FLIPBOOK PICK LIST · IP2-XXXXX
Cover: 17
Photos in order: 03, 15, 05, 07, 10, 01, 19, 20, 22
Full spreads: 03
Headline: (keep current)
Standout points: (keep current)
Sections: area, island, access, safety, family, buying
Off-market: no
Prepared for: -
Language: English
```

If Mark asks for the book straight away without picking, build a draft from your own picks
and send a numbered contact sheet (the pick list works) so he can ask for swaps.

## Step 4 · Write the spec

1. `cp properties/_new_property_template.py properties/ip2_XXXXX.py`
2. Fill in every `TODO`:
   - `REF`, `PLACE`, `VIMEO`, `MATTERPORT`, listing `url`, `airport_time_words`, `area_text`,
     `cover_key` (from the pick list), `splash_title`, `quote`, `quote_bg`.
   - Cover line (`TODO bedrooms · TODO highlight`).
   - Intro text page, figures (bedrooms, bathrooms, built m², price).
3. Lay out the body **in Mark's pick order**, using the page types in
   `docs/02-page-structure.md`:
   - ⤢ spread photos → `pano()`
   - strong single photos → `full()` with a caption
   - pairs of related photos → `stack_page()`
   - 3–4 rooms of a kind → `grid_page()`
   - story text → `text_page()` with `figures()`, `inset()`, `kv()`, `ticks()`
4. Put **one pull-out panel** on each of 4–6 photo pages with `extra=C("key", "tl")`.
   Don't put two panels on one page. `buying` goes on the viewing page.
5. Give chapter-opening pages `section="Name"` — the contents page builds itself from these.
6. Fill in Key Facts (`facts` table + `feats` chips) from the listing.
7. Leave out the `market` panel for homes well below prime level (€15–25k/m²) by removing it
   from `sections`.

## Step 5 · Build

```bash
python3 properties/ip2_XXXXX.py
# out/IP2-XXXXX-flipbook.html 1.6 MB, 18 pages, 16 photos
```

- If the page count is odd, `assemble()` adds a quote page before the viewing page automatically.
- Off-market version: `build(offmarket=True, prepared_for="Mr & Mrs Smith")` → `...-flipbook-offmarket.html`.
  Only build it when Mark asks.

## Step 6 · Check before sending

- [ ] **Size** 2–3 MB or less (phones). If bigger: fewer photos, or fewer spreads.
- [ ] **20–30 pages** — a magazine, not a book.
- [ ] Open it on a desktop browser **and** a phone: cover, contents links, every spread, panels
      not covering faces or key details (move with `"tl"`/`"tr"` or change the photo `pos`).
- [ ] Film / 3D tour button opens (needs internet).
- [ ] Print preview gives one A4 page per page.
- [ ] Facts match the listing. **Flag inconsistencies to Mark** instead of guessing
      (e.g. IP2-10886: "built 92 m²" vs "interior 110 m²" — the book uses the built figure).
- [ ] Leave out anything unlicensed or sensitive (e.g. unlicensed multi-use space).
- [ ] If the listing says photos are AI-edited / virtually furnished, say so in the contents
      note **and** the Key Facts small print.
- [ ] Panel facts are less than ~6 months old (`docs/04-sources.md`).
- [ ] No Knight Frank or other agency figures anywhere.

## Step 7 · Deliver

Send the single `.html` file. It works offline from email, WhatsApp, a USB stick or a web
server. `#p12` at the end of the URL opens page 12 directly.
