# Imperial Properties — Property Flipbook Kit

Everything used to make the magazine-style HTML property brochures ("flipbooks").
One Python command turns a property spec plus its photos into **one self-contained
`.html` file** (about 1.5–3 MB) that opens on any phone or computer, turns pages
like a magazine, prints to A4 and needs no server.

## What's in the kit

```
README.md                      this file
docs/
  01-step-by-step.md           the full workflow, from listing link to finished book
  02-page-structure.md         the page order, every page type, how pages pair into spreads
  03-style-rules.md            brand colours, fonts, editorial rules, image sizes
  04-sources.md                where the photos and every fact come from (and when to refresh)
engine/
  template.html                the HTML/CSS/JS shell: flip engine, lazy image loader,
                               film/3D-tour overlay, opening screen, print styles
  lib.py                       page building blocks, the pull-out panels, assemble()
  picker.py                    makes the photo pick list Mark uses to choose photos
  fetch_listing.py             downloads a listing's photos (1920px) and data
  setup.sh                     re-downloads the fonts and logo if ever needed
  fonts/                       Cormorant Garamond, DM Sans, Inter (only the files used)
  src/logo.svg                 Imperial Properties logo
properties/
  _new_property_template.py    starter spec for a new property (fill in the TODOs)
  ip2_10886.py                 Las Adelfas garden apartment (with 3D tour)
  ip2_10322.py                 Sol de Mallorca frontline villa (with film + floor plans)
  ip2_10337.py                 Port d'Andratx three villas (with film; off-market version)
examples/
  IP2-10886-flipbook.html      a finished book built from this kit
  IP2-10886-picklist.html      the matching pick list
```

## Quick start

Needs Python 3 with Pillow (`pip install pillow`).

```bash
# 1. photos + listing data
python3 engine/fetch_listing.py "https://www.imperial-properties.com/en/IP2-XXXXX-..." src_XXXXX

# 2. pick list for Mark (open the HTML, pick photos, press Copy)
python3 engine/picker.py IP2-XXXXX "Headline" src_XXXXX out/IP2-XXXXX-picklist.html

# 3. write the spec
cp properties/_new_property_template.py properties/ip2_XXXXX.py   # then fill in the TODOs

# 4. build
python3 properties/ip2_XXXXX.py        # -> out/IP2-XXXXX-flipbook.html
```

Read `docs/01-step-by-step.md` for the full process and checks.
