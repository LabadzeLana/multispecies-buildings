# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Multispecies Buildings is a single-page, self-contained web project (no framework, no build step, no
package.json) documenting the multispecies afterlife of Soviet mass housing in Tbilisi. It is bilingual
(Georgian `ka` / English `en`) and is developed via "vibe coding" directly in `index.html`.

## Commands

There is no build/lint/test tooling. Development is: edit `index.html` directly, then preview it.

- Serve locally: `python3 -m http.server 8743` from the repo root (matches `.claude/launch.json`), then
  open `http://localhost:8743/index.html`.
- There is no bundler/transpiler — HTML, CSS and JS all live inline in `index.html` and must stay valid
  vanilla browser code (no imports, no build-time templating).
- When using the preview tools, prefer serving `index.html` directly rather than opening it as a `file://`
  URL, since media paths are relative.

## Architecture (`index.html`)

Everything — markup, `<style>`, and the single `<script>` — lives in one file (~190 KB; no photos are
embedded — all media are separate files under `media/`). Key structure, in order:

1. **`<style>` (head)** — CSS custom properties in `:root` define the palette/fonts (`--paper`, `--ink`,
   `--oil`, `--vine`, etc.). A `[data-theme="dark"]` override exists but is unused by default — paper/light
   theme is the committed default regardless of OS dark-mode preference.
2. **`#cover`** — the fullscreen intro/landing overlay. It implements a scroll-driven "pull back from a
   doorway photo" effect (see `coverScene()` IIFE near the bottom of the script): scrolling `#cover` maps
   scroll position to a CSS `transform: translate+scale` on the `.cv-b` background layer. `PULLBACK_SRC`
   is the stem of the web copy `media/cover-doorway-pullback.{webp,jpg}` (built by
   `tools/make_cover_photo.py`); the photo is only requested via `window.__coverLoad()` when the cover is
   actually shown (first visit to `#/`, or the home button), never on direct links to other pages.
3. **`<header class="bar">` + nav** — top nav buttons use `data-nav` attributes (`building`, `inhabitants`,
   `senses`, `index`, `about`) that map to hash routes.
4. **`<main>` → `#stage` (SVG building elevation) + `#panel` (detail aside)** — the building drawing is a
   hand-authored SVG elevation built procedurally by `buildElevation()` (draws walls, windows, balconies,
   level marks, vine/snow/creature decorations as raw SVG path/rect strings). Clickable "hotspots" (circles
   + labels) are generated from `T.spaces` coordinates and injected into `#hotspots`.
5. **`.seasons` bar** — fixed bottom bar toggling `data-season` on `<html>` (`winter|spring|summer|autumn`),
   which drives CSS-only visual changes (vine opacity/color, snow visibility) via `html[data-season="..."]`
   selectors.
6. **`#view`** — the container for non-building "list" pages (Inhabitants, Senses, Index, About), rendered
   by `openView(kind, arg)`.
7. **`<script>` data model, then logic**, in this order:
   - `PLACES` — place metadata used by the standalone `ARCHIVE` taxonomy tree (a planning/content-inventory
     structure for future archive material — not yet wired into the live UI's routing).
   - `T` — the real content model driving the UI:
     - `T.spaces[]` — one entry per building hotspot (`id`, SVG `x/y` + label offset `lx/ly`, bilingual
       title/subtitle/lede/body text as `ka`/`en` pairs, `inh` (inhabitant ids), `sen` (sense ids), `media[]`
       of `{t: photo|audio|video|archive, src?, ka, en}`).
     - `T.inhabitants`, `T.senses` — dictionaries of cross-cutting tags (dog, grapevine, pigeon, rat, mould,
       cat / sound, smell, texture, damp, light), each with bilingual name + description, used both as
       space tags and as their own browsable list pages.
     - `T.seasonNotes` — bilingual caption text per season.
     - `T.about` — project intro + contributor bios.
   - Helpers: `$`, `el`, `L()` (current `<html lang>`), `tr()`.
   - `visited` — a `Set` persisted to `localStorage` (`msb.visited`) tracking which spaces the user opened;
     drives the "visited" hotspot style and Index-page status column.
   - `buildElevation()` — procedurally generates the SVG elevation markup (structure/shaft/openings/ground/
     life layers) and floor-number labels; called once on load.
   - `paintHotspots(activeId)` — refreshes hotspot label text/visited/active classes (language-aware).
   - `openSpace(id)` — renders the right-hand `#panel` for a given `T.spaces` entry (title, media slots via
     `mediaSlot()`, inhabitant/sense tag buttons, metadata fields, "spaces sharing inhabitants" cross-links).
   - `mediaSlot(m)` — renders one media item; if `m.src` is missing it renders a dashed "pending/not yet
     recorded" placeholder instead of a broken image — this is how not-yet-collected material is represented
     deliberately, not a bug.
   - `openView(kind, arg)` — renders the `#view` pages: `inhabitants`/`senses` (card grid), `one` (single
     inhabitant/sense detail with linked spaces — also where the `a-city-of-vineyards/index.html` sub-page is
     linked in, under the `grapevine` inhabitant), `index` (full space list), `about`.
   - `route()` — hash-based router (`#/`, `#/space/<id>`, `#/inhabitant/<id>`, `#/sense/<id>`,
     `#/inhabitants`, `#/senses`, `#/index`, `#/about`); also toggles `aria-current` on nav buttons.
   - `setLang(l)` / `setSeason(s, quiet)` — language is effectively pinned to `"en"` in `setLang` (Georgian
     content exists throughout via `.ka`/`.en` spans and `ka`/`en` data fields, toggled by CSS
     `html[lang="ka"] .en{display:none}` etc., but the language switcher itself currently forces `en`).
   - `init()` IIFE — restores season from `localStorage` (`msb.season`) and calls `route()`.
2. **Bilingual content convention**: every piece of UI copy exists as a `ka`/`en` pair — either as sibling
   `<span class="ka">`/`<span class="en">` in markup, or as `ka`/`en` (and `bka`/`ben`, `dka`/`den`, etc.)
   keys in the `T` data objects. When adding content, always add both language variants and follow the
   existing suffix convention (`b`=body paragraphs array, `d`=description, `sub`=subtitle).

## Related files

- `a-city-of-vineyards/index.html` — a standalone sibling page (own `<style>`; its photos and videos are
  the web copies in `media/vineyards/`) for one longer-form story; linked to from the main site only via the `grapevine`
  inhabitant's detail page (`openView`, kind `"one"`).
- `cover-pullback-patch.md` — a scoped patch spec describing exactly the `#cover` pull-back feature (markup/
  CSS/JS) in isolation; useful as a reference for how that feature is supposed to work, but the patch has
  already been applied to `index.html`.
- `media/` — every file the site loads (photos, audio, video, deep-zoom tiles); recorded in `IMAGES.md`
  (and `media/vineyards/manifest.json`), regenerated by the scripts in `tools/`. Original photos and
  recordings (e.g. `Dogs and Buildings/`, `building/`, the root camera files and WAVs) are kept on disk
  only, listed in `.gitignore`, and never referenced by the site.

# Standing rules for this project (Multispecies Buildings)

- English only on the site. Georgian text in source files is a direction, not content. Never invent facts, captions, credits, dates or authors; if something is missing, leave it empty and tell me.
- Files the site loads must be web copies in media/; originals stay untracked and are never loaded directly by the site.
- Make small, additive, minimal changes. Do not change text, routes, ids or other pages unless the task says so.
- Before starting, check that everything is committed (tell me if not). Git is the backup: do not create backup copies of files.
- Commit with the exact message given in the task. Do NOT push; I push myself.
- Photographs: originals are never modified, renamed, deleted or committed (their folders stay in .gitignore). Create outputs in media/ with descriptive lowercase ASCII hyphenated names: WebP + JPEG fallback, sRGB, ALL metadata (EXIF/GPS) stripped, never upscale, srcset/sizes, width/height attributes, lazy loading, files under 25 MB. Update the manifests and IMAGES.md. File name case matters on GitHub Pages.
- Privacy: when you add or change a photograph, tell me if faces, house numbers or car number plates are clearly visible. Do not blur anything yourself.
- If a request is ambiguous or you cannot identify what I mean, do not guess: report what you found and ask.
- Test in a real browser at 1440, 768 and 390 px; no console errors, no horizontal scrolling. For scroll animations also check prefers-reduced-motion. For image work also check the Network tab for 404s.
- Final report: short, at most 6 lines: what changed, what could not be tested, anything I must do.
