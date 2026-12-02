# Hero photographs (Inhabitants, Senses, Index pages)

`media/hero-*` holds the optimised hero photographs used as full-screen
`background-image` on the Inhabitants, Senses and Index list-view pages
(`heroPhoto()` + `.hero-container` in `index.html`).

- `hero-inhabitants-cat-window-{1600,2560}.{webp,jpg}` — Inhabitants page hero.
  A tabby cat sitting on a barred windowsill of a Soviet apartment building,
  the wall densely covered in climbing ivy. No human faces, no house numbers,
  no number plates visible. Source: `building/Inhabitants.jpeg` (Display P3,
  4032×3024, kept on disk only — the whole `building/` folder is in `.gitignore`).
- `hero-senses-tower-blocks-1512.{webp,jpg}` — Senses page hero. Three Soviet
  tower blocks silhouetted against a grainy dusk sky. No faces, no house numbers,
  no number plates visible. Source is only 1512 px wide, so a single size is
  produced at its native width. Source: `building/senses.jpg` (no embedded ICC
  profile, 1512×1002).
- `hero-index-pergola-facade-{1600,2560}.{webp,jpg}` — Index page hero. Looking
  up at a Soviet apartment building through a courtyard grapevine pergola. No
  faces, no house numbers, no number plates visible. Source:
  `building/index.jpeg` (Display P3, 4032×2268).

All outputs are uncropped (the hero crops via CSS `background-size:cover` and
per-page `background-position`), colour-managed to sRGB, all EXIF/GPS metadata
stripped, never upscaled. JPEG quality 76, WebP quality 74.

Regenerate with:

```
python3 tools/make_hero_photo.py
```

# Share images (Open Graph / Twitter)

`media/share/` holds the social-preview images referenced by the `og:image` /
`twitter:image` tags in `index.html` and `a-city-of-vineyards/index.html`.

- `share-main-1200x630.jpg` — cropped from the cover photograph
  `2022-07-06 13.29.46-1.jpg` (repo root).
- `share-grapevines-1200x630.jpg` — cropped from
  `media/vineyards/vineyards-12-vine-shadows-video-poster.jpg`, the same
  vine-shadow image used as the Grapevines page's own hero/background, at its
  higher-resolution (1920x1080) source so the crop needs no upscaling.

Both are 1200x630 JPEGs, sRGB, with all EXIF/GPS metadata stripped, kept under
300 KB. Source photographs are never modified — only read and cropped into
new output files.

Regenerate with:

```
python3 tools/make_share_images.py
```

# Building page: space panel photographs

Each space's photograph card (`mediaSlot()` in `index.html`, `media:[{t:"photo",base:...}]`
in `T.spaces`) loads `media/<base>-{480,800,1200}.{webp,jpg}` — flat filenames directly
under `media/`, not a subfolder, matching the panel frame's own ~1.86:1 aspect ratio
(1200x645 at full size).

- `panel-grapevines-overhead-vine-01-{480,800,1200}.{webp,jpg}` — the Grapevines panel's
  photograph, cropped (vertically centered, no upscaling) from `media/building/1.jpeg`,
  a source photo kept on disk only and never committed (see `.gitignore`). sRGB, all
  EXIF/GPS metadata stripped, each size under budget (480 ≈ 36 KB, 800 ≈ 90 KB,
  1200 ≈ 183 KB).
- `panel-dogs-street-dog-01-{480,800,1200}.{webp,jpg}` — the Dogs panel's photograph,
  cropped (full width, trimmed from the top only so the dog's feet stay at the frame's
  edge) from `media/dogs/12.jpg` (kept in the repo; not a hidden/original-only source).
  Colour-managed from the source's embedded Display P3 profile to sRGB, all EXIF/GPS
  metadata stripped, each size under budget (480 ≈ 14 KB, 800 ≈ 37 KB, 1200 ≈ 80 KB).
- Six panel photographs built from the root `building/` folder (originals kept on disk
  only, the whole folder is in `.gitignore`). Each is a full-width crop to 1200x645 with a
  chosen vertical window (`focal_y0` in the tool), never upscaled, colour-managed to sRGB,
  all EXIF/GPS metadata stripped; captions are intentionally empty ("caption to be added"):
  - `panel-loggia-enclosed-loggias-01-*` — Loggia panel, from `building/Loggia.jpeg`.
  - `panel-courtyard-overgrown-yard-01-*` — Courtyard panel, from `building/Courtyard.jpeg`
    (replaces `panel-courtyard-resting-dog-01-*`, removed as unused).
  - `panel-pipes-ground-pipe-01-*` — Pipes panel, from `building/Pipes.jpeg`.
  - `panel-elevator-door-stairs-01-*` — Elevator panel, from `building/Elevator.jpeg`
    (source is only 1200 px wide, so 1200 is its native width).
  - `panel-facade-vine-entrance-01-*` — Façade panel, from `building/Facade .jpeg` (the
    file name really has a space before the extension).
  - `panel-stairwell-entrance-landing-01-*` — Stairwell panel, from
    `building/Stairwell.jpeg` (the original carried GPS coordinates, stripped here).
  The Façade, Loggia and Stairwell panels previously used inline base64 images
  (`IMG.facade`, `IMG.loggia`, `IMG.stairwell`); the whole unused `IMG` object was removed
  from `index.html` on 2026-12-02 (still in git history).
- No manifest exists for these flat `media/panel-*` files; this section is their record.

Regenerate with:

```
python3 tools/make_panel_photo.py                 # all jobs
python3 tools/make_panel_photo.py --only panel-dogs-street-dog-01   # just this one
```

# Building page: hotspot zoom-in photographs (compare: drawing | reality)

Each entry in `BUILDING_ZONES` (`index.html`) carries its own `photo` + CSS `pos`
(background-position); clicking a hotspot zooms the camera into that zone, revealing the
photo as a plain `background-size:cover` image — one flat JPEG per zone, no WebP and no
base/detail tier (unlike the panel photographs above). These predate the project's media/
conventions (they came from the original interactive prototype) and are plain filenames
directly in `media/building/`, not the panel photos' naming scheme.

Several zones' photos didn't match their own title (Elevator showed a street scene with no
elevator, Stairwell showed an unrelated building, etc.) and were reassigned to a single
shared photograph of the building's own facade:

- `building-facade-main.jpg` — the building's own facade, upward angle, dominated by the
  central climbing vine. Colour-managed from the source's embedded Display P3 profile to
  sRGB, metadata stripped, 1600x1200 (native size, not upscaled), 439 KB. Cropped by
  `pos` alone (no separate file per zone) for: **Stairwell** (`50% 35%`), **Elevator**
  (`35% 55%`), **Courtyard** (`30% 75%`), **Grapevines** (`58% 45%`, centred on the vine
  itself), **Pipes** (`50% 72%`).
  Source: `media/building/main.jpg`, kept on disk only and never committed (see
  `.gitignore`).
- Roof, Façade, Loggia, Apartment and Basement keep their own original photographs
  (`roof.jpg`, `facade.jpg`, `loggia.jpg`, `apartment.jpg`, `basement.jpg`) — each already
  matched its title.
- Removed (now unreferenced, not originals): `stairwell.jpg`, `elevator.jpg`,
  `courtyard.jpg`, `pipes.jpg`, `building-grapevines-01.jpg` (replaced by the facade crops
  above), plus three files that were already unused before this change:
  `building-grapevines-01.webp`, `building-grapevines-01-detail.{jpg,webp}` (an
  unreferenced, same-resolution variant), and `vineyard.jpg` (an unrelated street photo,
  never wired into any zone).

Regenerate with:

```
python3 tools/make_building_facade_photo.py
```

# Grapevines story page: Creeping Agency strip photographs

`media/vineyards/` holds the web copies for `a-city-of-vineyards/index.html`; the batch
pipeline and its full file list live in `tools/vineyards/` (`plan.json` + `build.py` +
`encode.swift`, run as `swiftc -O tools/vineyards/encode.swift -o /tmp/encode && python3
tools/vineyards/build.py /tmp/encode`) and in `media/vineyards/manifest.json`.

- `vineyards-5-facade-vine-06.jpg` / `-06-1200.jpg` and `vineyards-5-facade-vine-07.jpg` /
  `-07-1200.jpg` — two added frames at the end of chapter 5's "Creeping Agency of
  Grapevines" filmstrip, cropped from `media/vineyards/2.jpeg` and `3.jpeg`. Those two
  source photos are kept on disk only and never committed (see `.gitignore`) — unlike the
  rest of this chapter's originals, they live directly in `media/vineyards/` rather than
  the gitignored per-chapter originals folder, because that is where they were supplied.
  sRGB (colour-managed from the source's Display P3 profile, not just stripped), all
  EXIF/GPS metadata removed, long edge 2400px/1200px, never upscaled.
  **Captions for these two frames are still empty** — no credit, place or date was
  supplied; search the page for "caption to be added" before publishing.

Regenerate with (`swiftc` toolchain working):

```
swiftc -O tools/vineyards/encode.swift -o /tmp/encode
python3 tools/vineyards/build.py /tmp/encode
```

If `swiftc` fails to build on this machine (SDK/toolchain mismatch), use the Pillow
fallback instead, which produces byte-identical output to the spec above:

```
python3 tools/make_vineyards_photo.py media/vineyards/2.jpeg media/vineyards vineyards-5-facade-vine-06
python3 tools/make_vineyards_photo.py media/vineyards/3.jpeg media/vineyards vineyards-5-facade-vine-07
```

# Grapevines story page: Labyrinths of Unintended Resistance (ch8) figures

- `vineyards-8-garages-vine-03.jpg` / `-03-1200.jpg` and `vineyards-8-garages-vine-04.jpg` /
  `-04-1200.jpg` — two added figures appended to chapter 8's "Labyrinths of Unintended
  Resistance" `.pair` layout, cropped from `media/vineyards/4.jpeg` and `5.jpg` (note the
  different extensions). Those two source photos are kept on disk only and never committed
  (see `.gitignore`), same arrangement as `2.jpeg`/`3.jpeg` above. sRGB (colour-managed from
  the source's Display P3 profile), all EXIF/GPS metadata removed, long edge 2400px/1200px,
  never upscaled.
  **Captions for these two figures are still empty** — no credit, place or date was
  supplied; search the page for "caption to be added" before publishing.
- The chapter's second original figure (`vineyards-8-garages-vine-02`, credited to Irakli
  Kochlashvili) was enlarged to the same displayed width as the first figure
  (`vineyards-8-garages-vine-01`) by giving it the `big` modifier class (see `.pair .big` in
  the page CSS), which places it in the grid's first, wider column on its own row, and
  widening its `sizes` attribute to match. No new image variant was needed: the existing
  2400px-wide file already covers the larger rendered width at 2x pixel density.

Regenerate the same way as the Creeping Agency frames above, substituting the source file
and output name:

```
python3 tools/make_vineyards_photo.py media/vineyards/4.jpeg media/vineyards vineyards-8-garages-vine-03
python3 tools/make_vineyards_photo.py media/vineyards/5.jpg media/vineyards vineyards-8-garages-vine-04
```

# Dogs story page: closing photograph (stZoomFigure)

- `dogs-last-photo-{1200,2400,3200}.jpg` / `.webp` — the Dogs page's closing photograph (a
  scroll-driven zoom-in/zoom-out, `stZoomFigure` in `index.html`), built from
  `media/dogs/Lastdog.JPG`. That source photo is kept on disk only and never committed (see
  `.gitignore`). sRGB (colour-managed from the source's own profile), EXIF orientation
  applied then all metadata stripped, width-resized (1200/2400/3200px, never upscaled beyond
  the original's 3360px), JPEG quality 72 alongside a WebP sibling at each width, loaded via
  a dedicated `<picture>` built by `stZoomImg()` (the rest of the Dogs page's photos keep
  using the simpler thumb+src `stImg()` srcset, left untouched).
- This replaces the former "cartoon-to-photo" closing element (`stCartoonFigure`, its
  `.st-cartoon` CSS and its 10 generated `dogs-final-cartoon-*` layer files, all removed).
  `tools/make_cartoon.py`, the script that generated those layers, is no longer used by
  anything but is kept in `tools/` in case it's wanted again. `media/dogs/24.jpg` and
  `media/dogs/thumb/24.jpg` (moved to `_to_delete/` on 2026-12-02, see the tidy note at the end) (the plain photograph the cartoon used to resolve into) are
  originals, not generated files, and are likewise kept in place though now unused.

Regenerate with:

```
python3 tools/make_lastdog_photo.py media/dogs/Lastdog.JPG media/dogs dogs-last-photo
```

# Grapevines story page: chapter 11 still photograph, resized

- `vineyards-11-leaf-collage-01-1400.jpg` — added so the chapter 11 photograph (the pressed
  vine leaf and leaf collage above the "While some of the vine's cuttings..." paragraph) is
  sharp at its new, much smaller rendered width (matching the "Grapevines as Trees of Life"
  photographs' own width, up to 680px, instead of filling the whole page column at up to
  1152px). Built from the already-committed `vineyards-11-leaf-collage-01.jpg` (2400x1800,
  the best available source — no separate uncommitted original exists for this one), sRGB,
  all metadata stripped, long edge 1400px (covers 680px at 2x pixel density), JPEG quality
  72, never upscaled. The existing `-1200.jpg` and un-suffixed 2400px files are unchanged
  and still in the `srcset`.

Regenerate with:

```
python3 -c "
import io
from PIL import Image, ImageCms, ImageOps
SRGB = ImageCms.createProfile('sRGB')
im = Image.open('media/vineyards/vineyards-11-leaf-collage-01.jpg')
im.load(); im = ImageOps.exif_transpose(im)
icc = im.info.get('icc_profile')
im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode='RGB') if icc else im.convert('RGB')
w, h = im.size
im = im.resize((1400, round(h * 1400 / w)), Image.LANCZOS)
im.save('media/vineyards/vineyards-11-leaf-collage-01-1400.jpg', 'JPEG', quality=72, optimize=True, progressive=True)
"
```

# Dogs story page: two added frames at the end of the first (street) gallery

- `dogs-gallery-1-111.jpg` / `-111-1200.jpg` — a frame appended to the end of the Dogs
  page's first gallery (`streetCarousel`, the filmstrip right after the intro text,
  shared/filmstrip-carousel.js). Built from `media/dogs/111..jpg` (note the literal double
  dot in that filename), kept on disk only and never committed (see `.gitignore`). sRGB,
  all metadata stripped, full size capped at the source's own resolution (2048px long
  edge, never upscaled) plus a 1200px-long-edge sibling — the same two-tier convention (no
  480/800 tier, no WebP) the gallery's other frames already use; `shared/filmstrip-carousel.js`
  only ever requests those same two URLs per photo, so adding a third size or a WebP source
  would need a change to that shared component, which this task didn't call for.
- `dogs-gallery-1-222.jpg` / `-222-1200.jpg` (built from `media/dogs/222.jpg`) was added
  alongside it at the same time, as the carousel's 8th and last frame, but was later removed
  — see "replace 5th photograph and remove the last" below. `media/dogs/222.jpg` itself
  stays listed in `.gitignore` in case it is still on disk, but no longer has a generated
  output.
- No manifest.json exists for `media/dogs/` (only `media/vineyards/` has one); this section
  of IMAGES.md is the only record of these files, same as the closing photograph above.

Regenerate with:

```
python3 tools/make_dogs_gallery_photo.py "media/dogs/111..jpg" media/dogs dogs-gallery-1-111
```

# Dogs story page: first (street) gallery, replace 5th photograph and remove the last

- `dogs-gallery-1-pine-yard.jpg` / `-pine-yard-1200.jpg` — replaces the 5th frame of the
  same `streetCarousel` filmstrip (previously `media/dogs/carousel/2.jpg` /
  `2-1200.jpg`, now removed as unused). Built from `"დალაგებული მასალა (ძაღლები)/In
  between 2.jpeg"` with the same tool and two-tier convention as the entry above (full size
  capped at the source's own resolution, 4032px long edge, never upscaled, plus a
  1200px-long-edge sibling; no WebP, matching this carousel's other frames).
- The carousel's 8th and last frame (`dogs-gallery-1-222.jpg` / `-222-1200.jpg`, see above)
  was removed outright; the carousel now has 7 frames.
- Source photo is kept on disk only; see the note above about its folder's git-tracking
  status.

Regenerate with:

```
python3 tools/make_dogs_gallery_photo.py "დალაგებული მასალა (ძაღლები)/In between 2.jpeg" media/dogs dogs-gallery-1-pine-yard
```

# Dogs story page: "Dog Gardens" section, two added photographs, one removed

- `dogs-garden-333.jpg` and `dogs-garden-444.jpg` (plus `thumb/dogs-garden-333.jpg` and
  `thumb/dogs-garden-444.jpg`) — two new photographs appended to the end of the "Dog
  Gardens" section (`storyOfPuppies` in `index.html`), in the section's own plain src+thumb
  convention (1600px long edge / 600px long edge, no WebP, matching sibling entries like
  `17.jpg`/`thumb/17.jpg`). Built from `media/dogs/333.jpeg` and `media/dogs/444.jpeg`. Both
  source photos are kept on disk only and never committed (see `.gitignore`). sRGB, all
  metadata stripped, never upscaled.
- `16.jpg` was removed from this section (replaced by the two new photographs). Its
  generated thumbnail, `media/dogs/thumb/16.jpg`, has been deleted (it was used nowhere
  else on the page). The original, `media/dogs/16.jpg`, is untouched and still in the repo,
  just no longer referenced from any page.
- No manifest.json exists for `media/dogs/` (only `media/vineyards/` has one); this section
  of IMAGES.md is the only record of these files, same as the other Dogs-page additions
  above.

Regenerate with:

```
python3 tools/make_dogs_photo.py media/dogs/333.jpeg media/dogs dogs-garden-333
python3 tools/make_dogs_photo.py media/dogs/444.jpeg media/dogs dogs-garden-444
```

# Dogs story page: "notAllowed" section, one added photograph

- `dogs-entrance-notices.jpg` (plus `thumb/dogs-entrance-notices.jpg`) — one new photograph
  added to the end of the section whose heading begins "Bonds of care and affection for
  dogs..." (`notAllowed` in `index.html`), in the section's own plain src+thumb convention
  (1600px long edge / 600px long edge, no WebP, matching sibling entries `5.jpg`/`13.jpg`).
  Built from `media/dogs/666.jpg`, kept on disk only and never committed (see `.gitignore`).
  sRGB, EXIF orientation applied (the source was stored landscape with a rotate-to-portrait
  EXIF tag), all metadata stripped — notably including embedded GPS coordinates the source
  carried — never upscaled.
- No manifest.json exists for `media/dogs/`; this section of IMAGES.md is the only record of
  this file, same as the other Dogs-page additions above.

Regenerate with:

```
python3 tools/make_dogs_photo.py media/dogs/666.jpg media/dogs dogs-entrance-notices
```

# Dogs story page: "Homes" section, one added photograph, two removed, new layout

- `dogs-home-doghouse-lot.jpg` (plus `thumb/dogs-home-doghouse-lot.jpg`) — one new photograph
  appended to the end of the "Homes" section (`homes` in `index.html`), in the section's own
  plain src+thumb convention (1600px long edge / 600px long edge, no WebP, matching sibling
  entries like `3.jpg`/`19.jpg`). Built from `media/dogs/555.jpeg`, kept on disk only and
  never committed (see `.gitignore`). sRGB, all metadata stripped, never upscaled.
- `8.jpg` and `9.jpg` were removed from this section. Their generated thumbnails,
  `media/dogs/thumb/8.jpg` and `media/dogs/thumb/9.jpg`, have been deleted (used nowhere
  else on the page). The originals, `media/dogs/8.jpg` and `media/dogs/9.jpg`, are untouched
  and still in the repo, just no longer referenced from any page.
- The "Homes" gallery's layout was also replaced: the decorative "building drawing" system
  (`INK`, `stRuler`, `stInk`, `stInkBleed` and all `.ink*` CSS — small line fragments cloned
  from the Building page's elevation drawing, used as section dividers, a left-margin section
  ruler, and a hover/scroll "develop" effect specifically over the Homes photographs) has been
  removed from the Dogs page entirely, per request. In its place, "Homes" now uses its own
  `.st-homes` grid — a 4-role cycle of column spans (7/5/5/7, alternating which side is wider
  each row, with a small vertical stagger) instead of the generic `.st-gallery` pattern the
  other sections use.
- No manifest.json exists for `media/dogs/`; this section of IMAGES.md is the only record of
  this file, same as the other Dogs-page additions above.

Regenerate with:

```
python3 tools/make_dogs_photo.py media/dogs/555.jpeg media/dogs dogs-home-doghouse-lot
```

# Ambient audio (Dogs story, Building page)

Both pages loop a "breathing" ambience through the same module, `shared/dogs-ambience.js`
(one `createAmbience({...})` call per page at the bottom of that file); the browser only
ever fetches and decodes the compressed files below, never a WAV.

- `media/dogs/dogs-ambience.{m4a,ogg}` — Dogs story (58.5 s loop, about -26 LUFS).
- `media/building/building-ambience.{m4a,ogg}` — Building page, from `building/building.WAV`
  (44.8 s, 48 kHz 24-bit stereo, -40.3 LUFS; kept on disk only, the whole `building/` folder
  is in `.gitignore`). Raised by +15 dB with a peak limiter at -3 dBFS to -26 LUFS (the Dogs
  file's level), then its last 3 s cross-faded into its first 3 s (equal power) for a
  seamless 41.81 s loop, trimmed to a whole number of 1024-sample AAC frames so the decoded
  buffer has no padded silence at the loop point. AAC 112 kbit/s = 582 KB, Opus 72 kbit/s =
  326 KB, no metadata. No manifest exists for audio; this note is its record.

Regenerate with (needs numpy and ffmpeg, e.g. the binary bundled with `imageio-ffmpeg`):

```
python3 tools/make_ambience_audio.py building/building.WAV media/building/building-ambience
```

# Privacy pass: metadata stripped from every web file, originals untracked (2026-12-02)

Every image and audio file the site loads now carries no EXIF/GPS/XMP/IPTC metadata and no
Display P3 profile (all colour-managed to sRGB, EXIF orientation applied to the pixels
first). Captions, credits and alt text are unchanged and stay in the same entries; only file
paths changed.

- **Cover photograph** — `media/cover-doorway-pullback.{webp,jpg}` (4032x3024, native size,
  never upscaled; WebP q30 ≈ 1.4 MB, JPEG q80 ≈ 3.1 MB fallback), built from the original
  `2022-07-06 13.29.46-1.jpg` (iPhone file, now kept on disk only). `PULLBACK_SRC` in
  `index.html` sets an `image-set()` (WebP, JPEG fallback), only when the cover is actually
  shown (`window.__coverLoad()`), never on direct links to other pages. The photo is very
  grainy: WebP q30 is visually the same as q78 at the cover's 2.6x zoom on a 2x screen;
  reaching ~1 MB would need q15, which visibly flattens the ivy and wall. Regenerate with
  `python3 tools/make_cover_photo.py "2022-07-06 13.29.46-1.jpg" media/cover-doorway-pullback`.
  `media/share/share-main-1200x630.jpg` is still cropped from the same original.
- **Dogs page, numbered photographs** — the numbered files `media/dogs/<n>.jpg` are
  originals (several carried iPhone EXIF; `14.jpg` and `21.jpg` carried GPS coordinates).
  Each one the page shows got a new web copy plus thumbnail (1600 px / 600 px long edge,
  same pixel size as before, JPEG q72, no WebP — the page's src+thumb convention), built
  with `tools/make_dogs_photo.py <original> media/dogs <name>`:
  `3` → `dogs-home-red-roof-doghouse`, `4` → `dogs-stairwell-two-sleeping-dogs`,
  `5` → `dogs-entrance-handwritten-notice`, `13` → `dogs-entrance-dog-looking-in`,
  `14` → `dogs-stairwell-landing-mattress`, `15` → `dogs-garden-ivy-tree`,
  `17` → `dogs-garden-fenced-yard`, `18` → `dogs-garden-three-puppies`,
  `19` → `dogs-home-shelter-by-gate`, `20` → `dogs-home-shelter-under-tree`,
  `21` → `dogs-home-plywood-shelter`, `22` → `dogs-home-crate-doghouses`,
  `23` → `dogs-home-shelter-by-court`, `25` → `dogs-soviet-poster`.
  The replaced generated thumbnails `media/dogs/thumb/<n>.jpg` for those 14 were deleted.
  All `media/dogs/<n>.jpg` originals are now kept on disk only (`.gitignore`).
- **Courtyard panel recording** — `media/building/courtyard-evening.m4a` (AAC 192 kbit/s,
  48 kHz stereo, 61.5 s, ≈ 1.5 MB, made with macOS `afconvert`; no tags beyond the
  container's own encoding dates), from the original `ZOOM0254_LR.WAV` (kept on disk only).
  Note: the panel's caption says "9 min", but the recording is 61 s; caption left unchanged.
- **Generated web files cleaned in place** (same names, same pixel size, the file's own JPEG
  quantisation tables reused, so quality and file size are unchanged): `media/about/*.jpg`,
  `media/building/{roof,loggia,apartment,facade,basement}.jpg`, `media/dogs/carousel/*.jpg`,
  `media/dogs/hero/preview.jpg`, the deep-zoom tiles `media/dogs/hero/{0,1}/*.jpg`, and
  `media/dogs/stairwell-poster.jpg`. Re-run with
  `python3 tools/clean_web_image.py <file.jpg> ...` (generated web files only, never originals).
- **No longer tracked by git** (files stay on disk, listed in `.gitignore`): the folder
  `დალაგებული მასალა (ძაღლები)/`, `About/`, `Dogs and Buildings/`,
  `a-city-of-vineyards/images/` (unused; five of its six photos carried GPS),
  `ZOOM0254_LR.WAV`, `2022-07-06 13.29.46-1.jpg`, `media/dogs/<n>.jpg`, and every
  `index-backup*.html` plus `index.backup.html`. Git history was not rewritten, so earlier
  commits still contain these files.
- Not loaded by the site and left as they were: the unused thumbnails
  `media/dogs/thumb/{1,2,7,10,11,12,24}.jpg` (still carry EXIF, no GPS), and the unused videos in
  `a-city-of-vineyards/video/`.

# Display-size variants: Dogs street carousel and Vineyards chapters 5, 7, 10 (2026-12-02)

The large 2400 px JPEGs were being downloaded for frames shown at 640–928 px. Each of these
photographs now also has WebP + JPEG variants at the sizes it is displayed at, with 2x for
high-density screens, built from the existing full-size web file (never upscaled; sRGB, no
metadata; JPEG q76, WebP q74) with
`python3 tools/make_responsive_variants.py <full.jpg> <out-stem> <widths>`:

- **Dogs street carousel** (`streetCarousel` in `index.html`, `shared/filmstrip-carousel.js`),
  widths 800/1280/1700, new descriptive stems (`stem` + `widths` on each entry):
  `carousel/12` → `media/dogs/carousel/dogs-street-brown-dog-graffiti-*`,
  `carousel/14` → `…/dogs-street-dog-pines-tyre-*`, `carousel/13` → `…/dogs-street-dog-underpass-*`,
  `carousel/7` → `…/dogs-street-dog-oleander-fence-*`, `carousel/1` → `…/dogs-street-dog-block-entrance-*`,
  `dogs-gallery-1-pine-yard` → `media/dogs/dogs-gallery-1-pine-yard-*`,
  `dogs-gallery-1-111` → `media/dogs/dogs-gallery-1-111-*`.
  The filmstrip now builds a `<picture>` per frame and only sets its sources once the frame
  is near the screen (the frames in view plus about one screen-width, at least 1400 px, ahead
  and behind — the next one or two frames); on the Dogs page nothing is fetched while the
  opening photograph is locked. `sizes` follows the frame height in
  `shared/filmstrip-carousel.css` × aspect ratio. The full-screen viewer still opens the
  full-size `src` (2400 px) files; the `small` 1200 px files are kept as its fallback preview.
- **Vineyards chapter 5** (`vineyards-5-facade-vine-01…07`, widths 800/1280/1700),
  **chapter 7** (`vineyards-7-private-vine-01` 800/1280/1800 — its source is 1800 px wide;
  `-02…06` 800/1280/1900, since that sequence is shown up to 928 px wide) and **chapter 10**
  (`vineyards-10-restored-pergola-04`, 800/1280/1700): `<picture>` with a WebP `<source>` and
  the JPEG variants on the `<img>`. Chapter 5's `sizes` now match the strip's real frame
  widths (they were too small on phones). The full-screen viewers still open the 2400 px
  files: chapters 5 and 10 via `data-full`, chapter 7 via the last entry of the JPEG `srcset`,
  which is therefore kept as the full-size file. All new files are listed in
  `media/vineyards/manifest.json`. At 1440 px on a 2x screen these 14 photographs now cost
  about 4.4 MB instead of 16.0 MB.

# Building page: zone photographs load on demand (2026-12-02)

The six zone photographs (`BUILDING_ZONES`, `media/building/*.jpg`) are no longer all
fetched when the Building page opens. A zone's photograph is fetched when its hotspot is
hovered, focused or touched, when the camera zooms toward the zone, or — for all of them —
when Compare is pressed; one that arrives while its zone is already open fades in instead of
popping. In addition, once the drawing is on screen all six are fetched in the background
while the browser is idle (`requestIdleCallback`, 2 s fallback), so the one-time first-entry
teaser plays by itself as soon as they have arrived, as before (it is still skipped if the
visitor has already clicked or zoomed).
The files themselves are unchanged JPEGs: re-encoding them to WebP was only smaller at a
quality that visibly softens them at the 7x zoom, so they were not converted.

# Dogs story page: galleries wait for the opening (2026-12-02)

The 1600 px gallery photographs below the opening (Homes, Dog Gardens, the entrance notices,
the stairwell photographs, the Soviet poster — built by `stImg()` in `index.html`, about
5.5 MB) no longer load while the opening photograph is locked full-screen: their sources are
queued while `html.st-locked` is set and handed to the browser when `stLock(false)` lifts it;
from then on the browser's own lazy loading fetches each one shortly before it is scrolled
to. Leaving the page before the opening is lifted discards the queue.

# Tidy: unused web files moved to `_to_delete/` (2026-12-02)

40 tracked web files that no page references and that a full browser run at 1440 and 390 px
never requested were moved, with their relative paths, into `_to_delete/` (kept on disk, in
`.gitignore`, no longer tracked; nothing was deleted):

- Not referenced anywhere: five old `a-city-of-vineyards/index-backup-*.html` copies, the old
  `a-city-of-vineyards/video/cutting-site.mp4` and `restoration-canopy.mp4`,
  `media/dogs/street.m4a`, `media/dogs/thumb/{1,2,7,10,11,12}.jpg`, the replaced Grapevines
  panel photograph `media/panel-grapevines-autumn-vine-01-{480,800,1200}.{jpg,webp}`, and the
  old share image `og-image-drawing.png`.
- Named only in these records: `media/dogs/thumb/24.jpg`; `media/vineyards/vineyards-2-metalwork-01`
  and `-02` (`.jpg` and `-1200.jpg`; chapter 2 shows the `vineyards-02-photo-*` copies); and the
  1200 px files replaced by the display-size variants: `vineyards-5-facade-vine-01…07-1200.jpg`,
  `vineyards-7-private-vine-01…06-1200.jpg`, `vineyards-10-restored-pergola-04-1200.jpg`. Their
  entries in `media/vineyards/manifest.json` carry a `moved_to` note.

The four tracked `.DS_Store` files were untracked and `.DS_Store` added to `.gitignore`.
