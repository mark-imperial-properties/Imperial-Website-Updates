# Imperial Properties website and brochures

This repository is where Mark (Imperial Properties, Mallorca) makes property brochures and publishes them, and changes www.imperial-properties.com. The website runs on the RealtyWare agency website engine; it is changed through the RealtyWare Websites API, one article at a time. `README.md` describes what is on the site and where; `articles.json` lists every article this repository manages (id, file, fields).

- New brochure, or a change to one: use the **`/brochure`** skill (`.claude/skills/brochure/SKILL.md`). It covers making the book with `flipbook/` and publishing it.
- Other website changes: edit the article's file under `articles/`, check it in a browser, publish with `publish.py`.

## Rules

- **The RealtyWare session id is private.** Ask Mark for it when you need the API, use it only as `RW_SESSION=<id>` in commands, and never write it in a file, commit or message to anyone else. Every call answering 400 means it has expired: ask for a new one. The API token comes from the environment's network secret for `nova.realtyware.net`, so this works in the **Default** cloud environment.
- **Ask before anything goes live**, and show Mark what will change (screenshots for anything visible).
- **Never overwrite someone else's edit.** `publish.py update` stops if the live article differs from the version committed here; pull it, compare, and ask.
- **Commit and push after every change that goes live**, so this repository always matches the site. Keep a copy of an article in `backups/` before a large change.
- **Check on the live site** after publishing, on desktop and phone (Playwright with Chromium at `/opt/pw-browsers/chromium`; scripts in `tests/`, run `npm install` there once).
- The website has five languages: en, es, de, fr, ru. Language versions of a page share a `contentId`. Brochures are in English; the pages about them are in all five.
- An article body holds at most about **256,000 characters**. Large files (photos, fonts, scripts) go to the CDN with `POST websites/documents`, at `https://media.realtyware.net/origins/44840e1891b9509a52c739e68c104369/documents/<name>`.
- The website's own CSS classes and ids start with `ws` (camelCase); `rw` belongs to the engine. Use the design tokens in the style sheet's `:root` (`--dark`, `--gold`, `--cream`, `--serif`, `--sans`, `--label`, …).
- The style sheet article (`articles/styleSheet.css`) is one file for the whole site: change only the block you are working on.

## Where things are

| Path | What |
|---|---|
| `flipbook/` | The brochure kit: `engine/`, one spec per property in `properties/`, `docs/` (start with `01-step-by-step.md`). Photos it downloads (`src_*`) and its output (`out/`) are not committed. |
| `brochures/` | Each published brochure as built (`<ref>.html`) and its card cover (`covers/`). |
| `tools/` | `publish_brochure.py`, `brochure_cover.js`, `brochures_pages.py` (the five brochures pages and the property-page button), `split_brochure.py`. |
| `articles/` | Copies of the live articles this repository manages. |
| `publish.py` | Update, create or pull articles listed in `articles.json`. |
| `tests/` | Browser checks against the live site. |
| `backups/` | Articles as they were before earlier changes. |
