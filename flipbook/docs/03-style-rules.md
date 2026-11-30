# 3 · Style rules

## Brand palette (from the imperial-properties.com CSS variables)

| Name | Hex | Used for |
|------|-----|----------|
| cream | `#FAF8F5` | text-page background, light text on photos |
| warm | `#EDE8DF` | image placeholder while loading |
| dark | `#1A1815` | back cover, dark pages, toolbar background |
| dark2 | `#2B2724` | headings and body text on cream |
| gold | `#C9A96E` | rules, big panel figures, buttons, labels on dark |
| gold2 | `#B8935A` | labels on cream, hover state |
| sub | `#5C564E` | body paragraphs |
| muted | `#8A8378` | captions, folios, small print |
| border | `#DDD6CC` | table lines, chip outlines |

## Typography

| Role | Font | Weights | Style |
|------|------|---------|-------|
| Headlines, big figures, quotes | **Cormorant Garamond** | 400, 400 italic, 500 | Cover title second line in gold italic |
| Body text | **DM Sans** | 400, 500 | Comfortable 1.66 line height |
| Labels, buttons, folios | **Inter** | 500, 600 | UPPERCASE, wide letter-spacing (0.14–0.2em) |

Fonts are embedded in the file (Latin subset, WOFF2) so the book looks right offline.
Sizes are in `cqw` (percent of page width) with a pixel minimum, so pages scale cleanly from
phone to large screen.

## Page format

- A4 proportion (1 : 1.4142). Desktop: two-page spreads with a 3D turn, spine shading and a
  peek on hover. Phone (< 820px wide or portrait): one page at a time, swipe to turn.
- Print / "Save as PDF": one page per A4 sheet, no margins, all images loaded first.
- Gold 1px rule under every heading; label → heading → rule → text is the standard stack.
- Photo captions: gold uppercase label + serif title, over a bottom gradient.

## Editorial rules (from Mark)

- **A magazine, not a book**: about 20–30 pages.
- Mallorca and buyer information goes in **small pull-out panels** on photo pages, never full
  pages: one headline fact, a line or two, a blog link.
- **No Knight Frank or other agency sources.** Official or neutral sources, or Imperial
  Properties' own figures.
- Prime price level **€15,000–25,000 per m²**, attributed to "Imperial Properties". Leave the
  market panel out for homes well below that level.
- British English, warm and factual. No hype words the listing can't back up.
- Never present unlicensed space as part of the home. Disclose AI-edited / virtually furnished
  photos in the contents note and the Key Facts small print.
- The Key Facts page always carries the standard legal small print (guidance only, verify
  independently, commission included, purchase taxes and fees apply).
- Off-market books: only when Mark asks.

## Performance rules (phones)

| Rule | Value |
|------|-------|
| Target file size | **2–3 MB** (a 6 MB book was slow on Mark's phone) |
| Spread photos | WebP, 1600px long side, quality 66 |
| Full-page photos | WebP, 1200px, q66 |
| Insets / grid / stack photos | WebP, 760px, q66 |
| Floor plans | WebP, 1100px, q80, flattened onto white |
| Opening screen photo | 640px, q45 — shows in ~0.5 s on 4G |
| Loading | Images stored as JSON at the end of the file, decoded only for the current spread ±2 |
| Video | Never embedded — Vimeo / Matterport open over the book and need internet |

Sizes are chosen automatically by `assemble()` from how each photo is used.

Reference sizes: IP2-10337 2.9 MB (29 photos, 30 pages) · IP2-10322 1.7 MB (17 images,
20 pages) · IP2-10886 1.6 MB (16 photos, 18 pages).

## Fixed contact details (back cover / viewing page)

- Santa Ponsa main office: Avinguda del Rei Jaume I, 111, Local 5, 07180 Santa Ponça
- Portals Nous marina office: Ctra. Andratx, 35, 07181 Portals Nous
- +34 971 692 434 Spain · +44 208 089 7182 UK · +46 812 400 455 Sweden · +1 646 980 4180 USA
- imperial-properties.com · info@imperial-properties.com
- WhatsApp: `https://wa.me/34971692434?text=…` (pre-filled with the reference)
- Imperial Properties Inmobiliaria CB · GOIBE724294/2024 · Members of ABINI & API
