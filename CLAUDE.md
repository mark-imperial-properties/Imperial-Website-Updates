# Imperial Properties website and brochures

This repository is where Mark (Imperial Properties, Mallorca) makes property brochures and publishes them, and changes www.imperial-properties.com. The website runs on the RealtyWare agency website engine; it is changed through the RealtyWare Websites API, one article at a time. `README.md` describes what is on the site and where; `articles.json` lists every article this repository manages (id, file, fields).

- **Reference: Gerrit's guide "RealtyWare Agency Website"**, https://claude.ai/artifact/9p66pVHCkBU5EPDcLkpZcv (a Claude Docs document: read it with the docs tools). It covers the API, every article type and field, merge fields, property search keys, engine hooks, contact forms, the blog, files and search engines. Read the parts you need before changing something new; where it and this file differ, ask.
- **Reference: Gerrit's "RealtyWare API guide"**, https://claude.ai/artifact/RbXxQnnGdajVok6YbmPRH3 (shared from RealtyWare; sessions here may not be able to open it: ask Mark to paste it). It covers every API call: websites, articles, AI blog writing, properties, contacts, exports, templates. Start a session with `GET session/settings`, which lists the API user's permissions per area. The templates part is summarised in `docs/realtyware-templates.md`.
- Email templates (the agency's RealtyWare emails): follow `docs/realtyware-templates.md`; copies are in `templates/`, earlier versions in `backups/`.
- New brochure, or a change to one: use the **`/brochure`** skill (`.claude/skills/brochure/SKILL.md`). It covers making the book with `flipbook/` and publishing it.
- Other website changes: edit the article's file under `articles/`, check it in a browser, publish with `publish.py`.

## Rules

- **The RealtyWare session id is private.** Ask Mark for it when you need the API, use it only as `RW_SESSION=<id>` in commands, and never write it in a file, commit or message to anyone else. Every call answering 400 means it has expired: ask for a new one. The API token comes from the environment's network secret for `nova.realtyware.net`, so this works in the **Default** cloud environment.
- **Ask before anything goes live**, and show Mark what will change (screenshots for anything visible).
- **Never overwrite someone else's edit.** `publish.py update` stops if the live article differs from the version committed here; pull it, compare, and ask.
- **Commit and push after every change that goes live**, so this repository always matches the site. Keep a copy of an article in `backups/` before a large change.
- **Check on the live site** after publishing, on desktop and phone (Playwright with Chromium at `/opt/pw-browsers/chromium`; scripts in `tests/`, run `npm install` there once).
- The website has six languages: en, es, de, fr, ru, sv. Language versions of a page share a `contentId`. Brochures are in English, with translations in es, de, fr and ru (`TRANSLATED` in `tools/brochure_list.py`); the brochures pages and the Brochure button are in all six.
- An article body holds at most **256,000 bytes** of UTF-8 (accented and Cyrillic letters take 2). Large files go to the CDN with `POST websites/documents` (photos, `.woff2` fonts, `.js`, `.pdf`, …; at most 50 MB), at `https://media.realtyware.net/origins/44840e1891b9509a52c739e68c104369/documents/<name>`. All of the agency's websites share that folder: use descriptive, unique names.
- After changing the menu, settings or the style sheet, **reload the website's cache** (`GET https://www.imperial-properties.com/api/rBuLv1i7tYXQhjnubfpaFg`). `publish.py` and `tools/publish_brochure.py` do it after every publish.
- Every page needs its own **title (30–60 characters) and description (70–155)**, in `articles.json` fields. One `h1` per page, a label on every form field, visible `:focus-visible` states, contrast of at least 4.5:1, small hover lifts (2 px; 1 px when pressed) and `prefers-reduced-motion` respected.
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
