---
name: brochure
description: Make a property flipbook brochure for Imperial Properties and publish it on www.imperial-properties.com, from the listing link to a live brochure with its card on the brochures pages and a Brochure button on the property page. Use when Mark asks for a new brochure, a change to one, or to republish one, e.g. "/brochure IP2-10500".
---

# Brochure: make it, publish it

One job in two halves. **Making** follows the flipbook kit in `flipbook/` (its `docs/` are the reference). **Publishing** uses the tools in `tools/`. Work from the repository root unless a step says `cd flipbook`.

Ask Mark at each checkpoint marked **Ask**. Never publish before he approves the finished book.

## Setup (each new session)

```bash
python3 -c "import PIL" 2>/dev/null || pip install pillow
(cd tests && npm install --silent)
```

Publishing needs the RealtyWare session id. **Ask** Mark for it when you get to publishing; keep it in the `RW_SESSION` environment variable of your commands only, never in a file or commit. The API token is added automatically by the environment (network secret for `nova.realtyware.net`). If every API call answers 400, the session id has expired: ask for a new one.

## Part 1 · Make the book (flipbook/)

Read `flipbook/docs/01-step-by-step.md` first; `02-page-structure.md`, `03-style-rules.md` and `04-sources.md` as you need them.

1. **Intake.** **Ask** for the listing link (or the RealtyWare `?a=` preview link for off-market homes) and the items in the intake table of `01-step-by-step.md` (film or 3D tour, floor plans, panels, public or off-market, "Prepared for", language).
2. **Photos and data.**
   ```bash
   cd flipbook && python3 engine/fetch_listing.py "<listing link>" src_XXXXX
   ```
   Note the photos marked small, and check the listing in a browser for a Vimeo film the page source does not show.
3. **Pick list.**
   ```bash
   python3 engine/picker.py IP2-XXXXX "Working headline" src_XXXXX out/IP2-XXXXX-picklist.html
   ```
   Send Mark `flipbook/out/IP2-XXXXX-picklist.html` (attach the file in the chat) and **Ask** him to paste back the copied pick list.
4. **Spec.** `cp properties/_new_property_template.py properties/ip2_XXXXX.py`, fill in every TODO and lay out the pages in Mark's pick order (`01-step-by-step.md` step 4, `02-page-structure.md`). The finished specs `ip2_10886.py`, `ip2_10322.py` and `ip2_10337.py` are worked examples.
5. **Build.** `python3 properties/ip2_XXXXX.py` writes `out/IP2-XXXXX-flipbook.html`.
6. **Check** everything in step 6 of `01-step-by-step.md`: size, page count, desktop and phone (screenshots with Playwright, `tests/node_modules`), film or tour button, print preview, facts against the listing, sensitive details, AI-edited photo note, panel facts under ~6 months old, no other agency's figures. List any inconsistencies for Mark instead of guessing.
7. **Ask** Mark to approve the book (send the `.html` file). Make his changes and rebuild until he approves.

## Part 2 · Publish it (repository root)

`<ref>` is the lower-case reference, e.g. `ip2-10500`.

1. **Copy the approved book in:** `cp flipbook/out/IP2-XXXXX-flipbook.html brochures/<ref>.html`
2. **Cover for the card:** `node tools/brochure_cover.js <ref>` → `brochures/covers/brochure-<ref>-cover.jpg`. Look at it.
3. **Publish the brochure:**
   ```bash
   RW_SESSION=<id> python3 tools/publish_brochure.py <ref>
   ```
   It splits the book (an article holds at most about 256,000 characters, so photos and fonts go to the CDN), uploads new files and the cover, and creates or updates `/brochures/<ref>.html`.
4. **Check it:** `node tests/check-brochure.js <ref>` must say the live copy is identical to the original.
5. **Card and button, in all five languages.** In `tools/brochures_pages.py`:
   - add the brochure at the **top** of `BROCHURES` (newest first), with the property's address in each language: take them from the `hreflang` links on the listing page (`curl -s <listing> | grep hreflang`);
   - add its card wording to `TEXT` in en, es, de, fr and ru: place, title, facts line. Use the place names the site already uses in each language (the area pages' names, e.g. Russian "Порт-д'Андрач", "Соль-де-Майорка"); number formats 3,899 (en), 3.899 (es, de), 3 899 (fr, ru).

   Then:
   ```bash
   python3 tools/brochures_pages.py
   git diff articles/          # only the new card and the new button entry should change
   RW_SESSION=<id> python3 publish.py update brochures.en brochures.es brochures.de brochures.fr brochures.ru propertyBrochureButton
   ```
6. **Check live:** the card on `/en/brochures` and the other four pages (cover loads, links work), and the Brochure button on the property page in each language. Property pages without a brochure must have no button.
7. **Commit and push** (`git add -A`, a clear message, `git push origin main`). Update the brochure table in `README.md`.
8. **Tell Mark** the live links: the brochure, the brochures page and the property page.

## Changing a published brochure

Rebuild it (Part 1 steps 5–7), copy it to `brochures/<ref>.html`, run `publish_brochure.py` again (it updates the page and uploads only changed photos), re-run the check, and re-make the cover if the cover changed (a new cover needs a new file name: the CDN keeps the first file of a name, so ask before replacing it).

## Removing a brochure

**Ask** first. Remove its entry from `BROCHURES` and `TEXT`, regenerate and publish the five pages and the button fragment, then unpublish or delete the `/brochures/<ref>.html` article.
