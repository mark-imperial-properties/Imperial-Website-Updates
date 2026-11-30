# 4 · Where the photos and facts come from

## Photos

| What | Source | How |
|------|--------|-----|
| Property photos | The listing's gallery on imperial-properties.com (served from `media.realtyware.net`) | `engine/fetch_listing.py` reads the page's JSON-LD `"image": [...]` array — the gallery in order, at 960px |
| 1920px versions | Same image, larger size | The script rewrites the image hash: chars 32–33 hold width ÷ 16 in hex (`3c` = 960). Set them to double (`78`) and add the old width ÷ 16 to the 32-bit big-endian number in chars 34–41, with carry. Example: `…3c02aa697c9…` → `…7802aa69b89…`. If the server only has a smaller original (e.g. IP2-10886 photo 25 is 584px), you get that. |
| Floor plans | Usually the last gallery images | Same download; used with `plan_page()` |
| Which photos, and their order | **Mark's pick list** | `engine/picker.py` → Mark's pasted "Cover / Photos in order / Full spreads" |
| Film | Vimeo, linked from the listing | Vimeo ID → `film_page()`. Check in a browser; not always in the page source. Not embedded. |
| 3D tour | Matterport iframe on the listing (`my.matterport.com/show/?m=ID`) | ID → `tour_page()`. `fetch_listing.py` finds it automatically. |
| Logo | `https://media.realtyware.net/image/f571fcf54daf34f2848f3a24952a3e800005afda4f4.svg` | `engine/src/logo.svg`; its fill is switched to `currentColor` so it shows cream on dark |
| Fonts | npm `@fontsource/cormorant-garamond`, `dm-sans`, `inter` @ 5.3.0 | `engine/fonts/`; `setup.sh` re-downloads them |

Photos are saved as `src_XXXXX/p01.jpg, p02.jpg …` — the number is the gallery position, which
is how Mark and the specs refer to them ("cover 17, spread 03").

Watch for **AI-furnished pairs** in galleries (the same room twice, empty and furnished — e.g.
IP2-10886 photos 04/05, 06/07 …). Use one of each pair and add the disclosure.

## Property facts

All from the **listing itself** (page text + `src_XXXXX/listing.json`) and anything Mark
supplies in the pick list:

- Price, bedrooms, bathrooms, built / plot / terrace m², year built, energy rating, features
- Descriptions are rewritten in the book's voice, never invented
- Where the listing contradicts itself, **flag it to Mark** and use the conservative figure
  (built area over "interior" claims), noting the choice

Location distances (e.g. "Port Adriano 1.2 km") are measured for each property; keep them
round and conservative.

## Pull-out panel facts (checked November 2026)

| Panel | Fact | Source | Refresh |
|-------|------|--------|---------|
| island | 2,756 sunshine hours a year | AEMET (Spanish state weather agency), Palma | yearly |
| access | ≈ 2 h from London, Paris, Frankfurt, Zürich; private-jet terminal; non-stop New York flights in summer | Aena (Palma airport); United Airlines | each season |
| safety | Spain 27th of 163 countries, ahead of the UK and US | Global Peace Index 2026, Institute for Economics & Peace | each June |
| family | 19 international schools on Mallorca | Imperial Properties schools guide (blog) | yearly |
| market | €15–25k per m² for the finest homes | **Imperial Properties** (Mark, Nov 2026) | ask Mark |
| buying | No restrictions on foreign buyers; Land Registry title | Balearic Parliament, Feb 2026 | when the law changes |
| area | Area name and short description | per property, written from the listing and local knowledge | per book |

**Refresh any panel fact older than about six months** before a new book goes out, and update
`AS_OF` and the text in `CARDS` in `engine/lib.py`.

**Never** use Knight Frank or other agencies' figures.

## Blog links used in panels

All on `https://www.imperial-properties.com/en/blog/`:

- `southwest-mallorca-climate-data-by-month`
- `international-schools-in-mallorca-2026-the-complete-family-guide-1`
- `mallorca-property-market-report-2026-prices-trends-and-what-the-data-shows`
- `balearic-government-non-resident-property-restrictions`
