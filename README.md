# Keyi's Garden — 100 days of frames (3D)

A walkable 3D garden: every day is one flower, and its head carries that day's picture. Time becomes space —
day 1 stands at the entrance, day 100 in the deepest part, and the garden grows denser the further you go.
Days that have not happened yet are pale silhouettes waiting to be filled in.

Static site, no build step. Serve the folder (`python3 -m http.server`) and open `index.html`
(ES modules need http, not `file://`).

## The idea
You are a butterfly entering the garden. Every flower holds one day; where you land, the garden wakes in colour.

- **Prelude** – a quiet invitation (`#intro`) sits in front of the garden, which is already growing behind it. One button flies you in
  (a link to a single day, `#day-27`, skips it).
- **You open on the bird's eye**: all 100 days at once, laid out as twelve small constellations (rings, crescents, spirals,
  sunflower-like clusters) along one winding path, joined by faint threads like a star map. Day 1 is on the left, day 100 on the right.
- **A quieter way in: dust.** Under the button, a small, low-contrast line (*Not comfortable with butterflies?*) opens a sentence and a link,
  *Explore as Dust*. The same garden and camera, with a different companion: a tiny soft warm-white speck with a barely-there trace, no wings,
  no landing, no pollen and no trembling (the flower still wakes, glows and turns to colour when you settle on it). The main button always means
  butterfly. The choice (`visitorMode`: `"butterfly"` or `"dust"`) is kept for the browser session in `sessionStorage`
  (`keyis-garden:visitorMode`); `src/Visitor.js` reads and writes it, `src/Dust.js` is the speck, and `GardenScene.setVisitorMode()` applies it.
- **Your cursor is a butterfly** (mouse only). It flutters after the pointer, beats its wings faster while travelling, and lands on the
  flower you hover; the flower answers with a ring of light and a little pollen.
- **Click a flower to land on it.** The camera descends and the day opens in two halves: on the left the flower itself, its head turned into the
  full-colour photograph (solid, not translucent, drawn above everything else, with the flowers that stood in front of it faded away); on the right
  the day's sketch as the panel's main picture, with the date, the note and previous / next. The flower stays awake in colour for as long as you stay on the page, counted top right ("3 of 44 flowers awake") and lit gold on the timeline; **a refresh starts every flower as a black-and-white sketch again** (nothing is stored). "reset" (hover the counter) lets the garden sleep again.
  There is no pollen after a click; only hovering stirs a little.
- **Overview** *(the way in; internally `top`)* – high above, slightly tilted, the whole field at once; every picture face-up. Days still to come are pale hollow silhouettes.
  It is a real place to explore: **scroll / pinch** draws nearer or further (anchored to the pointer, bounded: never so near the composition
  breaks, never so far it is unreadable), **drag / two-finger swipe / arrow keys / Shift+scroll** drift across the field (bounded too).
  Choosing "Overview" again re-frames the whole field.
- **Bird's-Eye View** *(internally `overview`)* – standing on a hill: up, pulled back, looking diagonally across the garden.
- **Ground View** *(internally `walk`)* – on the ground, at the height of the flowers: one day at a time.
One camera eases between designed viewpoints (`CameraController.js`); click any flower from any view to descend into that
day, and "Back to the garden" returns you to the view you left. `Esc` steps back to the Overview. Vertical control stays limited:
`Shift`/`Alt` + scroll, or dragging up/down, lifts the camera a little while exploring.

## Controls
- **Scroll / ↑ ↓ / swipe**: walk deeper or back (slow, eased). Mouse only tilts the view a little; drag turns your head.
- **Hover** a flower: it wakes (turns to you, brightens, glows) and shows the day and date.
- **Click / tap**: the camera flies to the flower and the day opens (photo, date, note, sketch, previous / next).
  Esc or "Back to the garden" returns you to where you were. Each day has a link: `#day-27`.
- **Timeline** (bottom): Day 01 ——— Day 100. Lit ticks are the days in view; click one to walk there.

## Code map (`src/`)
| file | job |
|---|---|
| `main.js` | boots the scene, WebGL fallback |
| `GardenScene.js` | assembles everything, hover / click, UI wiring, adaptive resolution |
| `Intro.js` | the prelude page |
| `Butterfly.js`, `Dust.js`, `Pollen.js` | the two possible visitors (butterfly cursor / speck of dust), and the pollen a butterfly stirs up |
| `Visitor.js` | the chosen visitor mode, kept for the session |
| `Visits.js` | which flowers have been awakened during this visit (not remembered across a refresh) |
| `layout.js` | where each day lives: twelve constellations (ring / arc / spiral / cluster) along a winding path, two clearings; terrain height |
| `FlowerField.js` | maps the day data onto `Flower`s, instanced stems / leaves / shadows / seedlings, lazy texture loading |
| `Flower.js` | one flower: stem, leaves, round picture head, hover animation |
| `CameraController.js` | the three views (presets + eased transitions), scroll walking, parallax, drag, fly-to-flower |
| `ViewSwitcher.js` | the Ground View / Bird's-Eye View / Overview control |
| `Terrain.js`, `Atmosphere.js` | ground, hills, sky, light, fog, grass, floating motes |
| `DayOverlay.js`, `ProgressIndicator.js` | the day panel and the timeline (HTML, outside the 3D scene) |

Three.js r187 is vendored in `vendor/` (MIT, no npm needed).

## Typography
Two local fonts, both SIL Open Font License, loaded with `@font-face` from `fonts/` (no Google Fonts, no CDN):
- **Mystery Quest** (`fonts/MysteryQuest-Regular.ttf`, `--display`): the way-in title and button, the top-left signature, the day's title.
- **Comic Neue** (`fonts/ComicNeue-Regular.ttf`, `--body`): everything that is read or used: notes, dates, hints, buttons, the timeline.
Neither has bold, italic or arrow glyphs, so `font-synthesis: none` is set (no faked styles) and the arrows are small inline SVGs.
Text is written in normal capitalisation; there is no `text-transform: uppercase` anywhere.

## Adding days
1. Put the sketch and photo in the upload folder as `<n>s Large.jpeg` and `<n>p Large.jpeg`.
2. `python3 tools/build_garden.py "S for Sketches；P for Photos"` makes the web-sized photo, the transparent sketch
   the two round flower-head textures (`assets/heads/dayNN.webp` ink, `dayNN-color.webp` for awakened flowers), and rewrites `data.js`. Existing outputs are kept (`--rebuild` redoes all).
3. Titles / notes: `captions.json` → `{"27": {"title": "...", "caption": "..."}}`, then run the script again.
4. `python3 tools/bump_version.py` before pushing, so browsers fetch the new files.

Settings (title, `startDate` that dates every day) are in `config.js`.

## Detail view notes

- Opening a flower morphs its round head into a square the same size as the sketch tile on the right (~0.5 s, shader SDF blend); closing reverses it. Both squares share one layout function (`layoutDetail` in `GardenScene.js`).
- The coloured square is a 640 px crop, `assets/squares/dayNN.webp`, built by `tools/build_garden.py` (small originals are Lanczos-upscaled and lightly sharpened; re-upload a bigger original for Day 3 for real detail).
- Pollen grains are flat 2–4.5 px discs in two warm tones, only on butterfly hover.

## Home and Reset Garden

Small links bottom-right. **Home** brings the intro back (no reload; visited flowers stay in colour, because they live in `Visits` in memory for the page's lifetime). **Reset Garden** (after a soft confirmation) clears `Visits`, puts every flower back to sleep, resets the camera, then shows the intro.

## Detail view layout (current)

`layoutDetail()` in `GardenScene.js` sizes one composed section: the colour square and the sketch tile are the same size and level (the camera aims so the square's centre lands on the tile's centre line), a 40 px gap apart, and the pair is centred on the screen. Home / Reset Garden sit in a small pill above the Explore / Overview / Bird's eye pill. Flower heads use a thin feathered edge (`flower_head` in `tools/build_garden.py`) so the bird's eye stays crisp.

## Clarity (no fog)

The grain/multiply overlay (`.veil`) is gone (only a faint edge vignette remains), fog barely touches the garden from above (`updateFog`), heads are fully opaque with full-strength ink, and the ground is lit brighter with a cleaner ivory. The UI pills are more opaque, and the intro's backdrop blur is lighter.

## Days 45–80 and dates

Source files live in `S for Sketches；P for Photos/` (`45P.jpg`, `45S.png`, …; the number is the day). Photos are stored already rotated upright (no EXIF reliance). `python3 tools/build_garden.py "S for Sketches；P for Photos"` builds only what is missing. Day 1 is August 25, 2026 (`startDate` in `config.js`); every later day is the next calendar day.

## Leaving the page

`guardLeaving()` (GardenScene.js) asks the browser to confirm a refresh / tab close / navigation away once a flower has been woken or the visitor is out in the garden (not on the untouched prelude). It is the browser's own prompt and changes no state. Awakened flowers are still in memory only, so continuing a reload puts them back to sleep. **Home** keeps them, **Reset Garden** (custom dialog) clears them.

## Instruction pop-up

The `#hint` element is a small warm pop-up (title + one line + ×). `showHint("guide")` runs shortly after entering the garden and on a view change; `showHint("idle")` runs after 10 s without interaction. It hides on dismiss, on interaction, or after a timeout, and never shows over the prelude or an opened day.

## Two ways to move

Mouse / Trackpad: drag, scroll, click. Keyboard: Ground View and Bird's-Eye View ↑ forward · ↓ back · ← → turn (keys combine); Overview ↑ ↓ ← → pan across the whole field, scroll to zoom. Keys are held state read once per frame with dt (`applyKeys` in CameraController.js). The pop-up and first page show both methods and follow the active view.

## Photo framing

Each sketch is a re-framed part of its photograph, so each day's colour square is cut by `tools/framing.json` (`[cx, cy, size, rot]`; see the `_notes` key there) instead of one centred crop. `tools/find_framing.py` suggests windows by matching each sketch's ink to the photo's edges; the final values were set by eye. After editing the file: `python3 tools/build_garden.py "S for Sketches；P for Photos" --squares`. The original photos are never changed. Day 61 is flagged (its sketch does not match its photo) and keeps the old default crop.

> Naming: the three views are shown as **Ground View**, **Bird's-Eye View** and **Overview**. The names in code (`walk`, `overview`, `top`) are unchanged on purpose.

The idle reminder is lighter than the one shown on entering a view: any mouse move, click, scroll, drag, touch or key press fades it out at once (`hideHint(true)`); the entering-a-view instruction keeps its × and its 10 s timeout.

Idle reminder timing: it appears after 30 s in a row without input, stays until the visitor moves again or presses its ×, and the 30 s then start over. The instruction shown when a view opens keeps its 10 s auto-dismiss.

## 中文 / English

`src/i18n.js` holds both languages (English is what the HTML says). Static text carries `data-i18n*` attributes, scripts call `t("key")`, dates use the locale (`2026年8月25日`). The 中文 / English button sits at the top right of the first page and of the garden; the choice is remembered in the browser (`keyis-garden:lang`, separate from the garden's progress, so Reset Garden keeps it). English is the default (a Chinese browser is not switched automatically). The Chinese face is LXGW WenKai (a soft hand-written Kai), cut down to the characters used with `tools/subset_cjk.py` into `fonts/GardenKai-Regular.ttf` (see `fonts/GardenKai-NOTICE.txt`); Latin letters keep Mystery Quest / Comic Neue. Chinese day titles and captions in `captions.json` work as they are; run the subset script again so their characters are in the font file.

## Site icon

The tab icon is the penguin from `网站icon.png`, cut to its outline and scaled to 115% of an ordinary icon's size (the penguin fills ~97% of the square, an ordinary icon ~84%): `favicon.ico`, `assets/icons/*` (the untouched original is `assets/icons/site-icon-original.png`). The language button now sits at the far right of the top-right group.
