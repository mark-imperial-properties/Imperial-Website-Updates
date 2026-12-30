# Imperial Properties website

Working files for [www.imperial-properties.com](https://www.imperial-properties.com), which runs on the RealtyWare agency website engine. The live website is the source of truth. These files are copies of its articles, plus the scripts and checks used to change them.

## Expose pages: photo layout (November 2026)

Property (expose) pages show the photos directly under the main photo instead of below the description:

| Area | Wide screens (576 px and up) | Portrait phones |
|---|---|---|
| Main photo | Full width, engine height (45% of the width, 400 px to 90% of the screen) | Full width, 3:2 |
| Browsing | Arrows on the photo, counter "3 / 34" | Swipe the photo, counter top right |
| Action icons (Photos, Location, Enquire, Share, PDF, QR Code, Selection) | See-through panel floating on the left of the photo; icons only on photos under about 600 px tall | Slim row under the photo |
| Photo strip | All photos in one swipeable row with arrows; the photo shown above is highlighted | Same, no arrows |
| Full-screen viewer | Every photo fills the screen | Same |
| Ask Aimée bar | Fades out while over the photos or while the viewer is open; never while a chat is open | Same |

It lives in two articles:

| Article | Type | Id | File |
|---|---|---|---|
| CSS (the website style sheet) | 23 StyleSheet | `8a7fc6482b0c63d616e03a22d8a81af5` | `articles/styleSheet.css`; the photo layout is the block at the end that starts `/* Expose pages: photo strip`, also kept alone in `articles/styleSheet-exposePhotoStrip-block.css` |
| Expose photo strip | 8 BodyFragment | `02ecbf04645da427f38d3a251ef523f3` | `articles/exposePhotoStrip.html` |

To switch the whole layout off, unpublish the "Expose photo strip" fragment: the CSS only applies to the elements the script adds or marks, so pages go back to the engine's layout.

The fade-out of Ask Aimée depends on the widget's `#aimee-launcher`, `#aimee-nudge` and the `aimee-open` class on `<html>`. If the widget renames them, the fade stops and Aimée simply stays visible.

## Brochures (November 2026)

[/en/brochures](https://www.imperial-properties.com/en/brochures) lists the flipbook brochures, one card each (cover, place, facts, "Open brochure", "View the property"). It is the last item in the Buy menu in all five languages; the brochures themselves are in English and keep their own `noindex`.

| Language | Page | Article id |
|---|---|---|
| English | [/en/brochures](https://www.imperial-properties.com/en/brochures) | `3bb83a836e8ef7e3b8323a252fdc565a` |
| Spanish | [/es/folletos](https://www.imperial-properties.com/es/folletos) | `b3f34c6d9c6a61750f243a252fe5f372` |
| German | [/de/broschueren](https://www.imperial-properties.com/de/broschueren) | `72ccb2fc9583d6c25c6d3a252fe5f46c` |
| French | [/fr/brochures](https://www.imperial-properties.com/fr/brochures) | `888878e11028980fc5773a252fe5f52a` |
| Russian | [/ru/broshyury](https://www.imperial-properties.com/ru/broshyury) | `0046f926128fb50e31023a252fe5f5e7` |

The five pages share the English page's contentId, so each lists the others as language versions. They are written by `tools/brochures_pages.py` from one list of brochures and the wording for each language.

| Brochure | Page | Article id |
|---|---|---|
| IP2-10918 Seafront Apartment, Port Adriano (El Toro) | [/brochures/ip2-10918.html](https://www.imperial-properties.com/brochures/ip2-10918.html) | `4568a55b532d9f871d983a25d8953abc` |
| IP2-10926 Stone House, Calvià Village | [/brochures/ip2-10926.html](https://www.imperial-properties.com/brochures/ip2-10926.html) | `0e2067bc56d8406e0a1f3a25b6e26042` |
| IP9-10184 Newly Built Villa, Nova Santa Ponsa | [/brochures/ip9-10184.html](https://www.imperial-properties.com/brochures/ip9-10184.html) | `6c8f018ab4a5cc2eb7343a253e10a502` |
| IP2-10337 Three Villas Above Port Andratx | [/brochures/ip2-10337.html](https://www.imperial-properties.com/brochures/ip2-10337.html) | `cbb81705856be77a269a3a252fd7ed8f` |
| IP2-10322 Frontline Villa, Sol de Mallorca | [/brochures/ip2-10322.html](https://www.imperial-properties.com/brochures/ip2-10322.html) | `38a7207d6ee4fe97f18b3a252fd7ec79` |
| IP2-10886 Garden Apartment, Nova Santa Ponsa | [/brochures/ip2-10886.html](https://www.imperial-properties.com/brochures/ip2-10886.html) | `af9749324be72b13e6a73a252fd7ea36` |

The section pages are `articles/brochures.<lang>.html`; their card styles are the "Brochures page" block in the style sheet, also in `articles/styleSheet-brochures-block.css`.

A website article holds at most about 256,000 characters, and a brochure with its photos and fonts embedded is 1.5 to 6 MB. So each brochure is published as a StandaloneHtmlDocument (type 26) of about 100,000 characters, and its photos and fonts are files on the CDN (`brochure-<ref>-…`):

```
python3 tools/split_brochure.py brochures/ip2-10886.html ip2-10886 https://media.realtyware.net/origins/44840e1891b9509a52c739e68c104369/documents
```

writes `build/<ref>/page.html` (the article body) and `build/<ref>/files/` (upload each with `POST websites/documents?name=…`). The originals stay in `brochures/`, the card covers in `brochures/covers/`. Each published brochure was checked pixel-identical to its original after four page turns.

Property pages with a brochure (IP2- and IP9- references) get a **Brochure** button (in the page's language) beside WhatsApp, Call and Arrange a viewing, opening the brochure in a new tab; on phones it takes its own line. It comes from the "Property brochure button" body fragment (`articles/propertyBrochureButton.html`, id `37d241bea8213d698f583a253de3d268`), which `tools/brochures_pages.py` also writes from the brochure list.

IP2-10918 (with its Vimeo film) and IP2-10926 (no film or tour on its listing) was built the same way by `tools/make_brochure_ip2_10918.py` / `tools/make_brochure_ip2_10926.py`, with photos chosen in the visual picker. IP9-10184 was built from the IP2-10886 flipbook by `tools/make_brochure_ip9_10184.py` (photos from the listing's gallery, wording from the listing).

**Phone page turns.** The brochures use the 3D page turn, which works well on Android. On iPhones it flickered (a grey flash while turning), caused by the dimming layer drawn over the page during the turn. All four brochures now have one CSS rule that removes that layer on phones only (`body.single .face::before{display:none!important}`); the turn itself and the desktop view are unchanged. Confirmed on an iPhone with IP9-10184 first. `tools/phone_flip_fix.py` is an unused heavier alternative (cross-fade instead of flip).

**Films.** If the property's listing has a video (a `player.vimeo.com/video/<id>` iframe) or a Matterport 3D tour, the brochure gets a "The Film" / "3D Tour" page early in the book, with a poster photo, a play button that opens the film over the page, and a link to Vimeo. IP9-10184 has one (Vimeo 1248629534; see `tools/make_brochure_ip9_10184.py`) and so does IP2-10337 (Vimeo 939614770, added with `tools/add_film_page.py`, which ports the film style and script into an older brochure and puts the page right after the contents). The other two brochures: IP2-10322 has its film and IP2-10886 has a 3D tour.

To add a brochure: split it, upload its files, create the type 26 article at `/brochures/<ref>.html`, photograph its cover for the card, add it and its wording in each language to `tools/brochures_pages.py`, run it, and update the five pages and the "Property brochure button" fragment.

## Translated brochures (November 2026)

Every brochure also exists in Spanish, German, French, Russian and Swedish, at `/brochures/<lang>/<ref>.html` (for example `/brochures/de/ip2-10337.html`). The Swedish Brochures page is `/sv/broschyrer` (key `brochures.sv`), the blog index `/sv/blogg`. Each language's Brochures page and each property page's Brochure button link to the brochure in the visitor's language; a brochure that is not translated yet links to the English one (`TRANSLATED` in `tools/brochure_list.py`).

```
python3 tools/translate_brochure.py extract      # build/translate/strings.json: every English string once, ids kept stable
# translate it into build/translate/<lang>.json ({id: translation}), then
python3 tools/translate_brochure.py apply de     # brochures/de/<ref>.html for every brochure
node tests/check-brochure-overflow.js brochures/de/*.html
RW_SESSION=<id> python3 tools/publish_translations.py de create   # or update
```

The translated pages use the same photo and font files on the CDN as the English ones, so nothing is uploaded. The translations were written by a model, not a native-speaking translator: they are worth a read-through by someone who speaks each language. `tests/check-brochure-overflow.js` flags text that runs off a page or over its page number. `build/` is not committed, so a new container has no earlier translation files: translate only the new brochure (`extract`, translate the strings whose context starts with its ref plus the `script` ones, `apply <lang> <ref>`). When a brochure changes in English, re-run `extract` (new strings get new ids), translate the new ones, then `apply` and `update` for each language.

## Publishing

```
RW_SESSION=<session id> python3 publish.py pull styleSheet
RW_SESSION=<session id> python3 publish.py update exposePhotoStrip
```

`articles.json` holds the origin and website ids and each article's id, file and fields. The session id is private: pass it in `RW_SESSION`, never commit it. The API token comes from the cloud environment's network secret for `nova.realtyware.net`. An update stops if the live article changed since the last pull or publish, so nobody's edit is overwritten unseen.

## Checks

The scripts in `tests/` open the live site in Chromium and check the layout at five screen sizes, swiping and arrows, the full-screen viewer, the action icons and the Aimée fade. Each prints one line per screen size and saves screenshots in `tests/screenshots/`.

```
cd tests && npm install
node check-layout.js live
```

They expect Chromium at `/opt/pw-browsers/chromium`, as in Claude Code cloud sessions. Without `live`, `check-layout.js`, `check-aimee-fade.js` and `check-swipe-and-arrows.js` test the local files by putting them in place of the live versions in the browser only.

## Backups

`backups/` holds the style sheet and fragment as they were before each change, named after the change that followed. `styleSheet-original-before-any-change.json` is the style sheet before the photo layout work began.
