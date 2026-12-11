# YCV (YouCam Video) — prototype project doc

Skill: `pf-app-prototype` v1.8.4
Figma: `iCFS0bIew8BO4Db3sFgJ8e` (claude_working) → section `ycv_launcher` (1278:138983)
 - `L_Launcher_C_1_L` (1278:138985) — empty prompt state
 - `L_Launcher_C_2_L` (1278:138984) — filled prompt state (text + 2 attachments + selected chips)

## Modes (0.1)

| Variable | Value |
|---|---|
| `UI_SOURCE` | `figma-spec` — Claude draws every element in HTML/CSS/SVG; only photos/videos are files |
| `DELIVERY` | `hosted` |
| `FRAME` | `320×693` |

## Constants (0.3)

| Constant | Value | Note |
|---|---|---|
| `LANG` | `en` | design copy is English |
| `BG` | `#ffffff` | `ycv/bg`; the launcher paints a gradient wash over it |
| `STATUS_BAR_H` | `44` | design's own status-bar component height (desktop frame only) |
| `HEADER_H` | `44` | `top` is 88 tall = 44 status band + 44 `Header` row |
| `BOTTOM_BAR_INCLUDES_HOME_INDICATOR` | `true` | `nav_home` = 4 top + 42 tabs + **22 bottom padding**; that 22 stands in for the home indicator. Needs one device check (see History) |
| `BRAND` | `YouCam Video` | |
| `WRAPPER_APP` | `PF App Prototype` | opened through https://proto-hub-nine.vercel.app/ (link generator → WKWebView, full screen) |
| `FRAME_HEIGHT` | `lvh` | inside the wrapper there are no browser bars, so `lvh` == `inner` |
| `PHONE_STATUS_BAR` | `none` | asked 2026-11-27, answered by Vita. safe-top band stays blank on the phone; desktop still draws the bar |
| `STATUS_BAR_OFFSET` | `0` | not applicable while `PHONE_STATUS_BAR = none` |
| `QR_STEPS` | *(n/a)* | `local-qr` not in DELIVERY |

## Tokens (3) — read from Figma variables on node 1278:138985

| Token | Light value | Figma variable |
|---|---|---|
| `--bg` | `#ffffff` | `ycv/bg` |
| `--card` | `#ffffff` | `ycv/launcher_tile_bg` |
| `--card-2` | `#ffffff` | `ycv/white-white` (fixed, never inverts) |
| `--accent` | `#49c6ef` | `ycv/main-blue` |
| `--accent-2` | `#28b1de` | `ycv/dark-blue` |
| `--accent-deep` | `#03ade2` | `ycv/light-blue` |
| `--accent-icon` | `#029acb` | `ycv/launcher_icon_blue` |
| `--border` | `#c9ced7` | `ycv/card-stroke` (0.6px) |
| `--border-subtle` | `#ebebecb2` | `ycv/card-stroke_light` |
| `--text` | `#212127` | `ycv/main-text` |
| `--text-muted` | `#676779` | `ycv/main-text_sub` |
| `--on-accent` | `#ffffff` | `ycv/04` |
| `--pf-pink` | `#f23b77` | `PF_pink` |
| `--perfect-pink` | `#e62d82` | `PerfectPink` |
| `--m-text-a10` | `#2121271a` | `main-text/m-text-alpha-10` |
| `--m-text-a20` | `#21212733` | `main-text/m-text-alpha-20` |
| `--m-text-a0` | `#21212700` | `main-text/m-text-alpha-0` |
| `--m-blue-a30` | `#49c6ef4d` | `main-blue/m-blue-alpha-30` |
| `--m-blue-a40` | `#49c6ef66` | `main-blue/m-blue-alpha-40` |

Type: `SF Pro Text`. Named style read so far — `Mobile/Bold/Title 5` = 15px / 700 / 18px line-height / 0 letter-spacing.

Dark mode: not in scope for this prototype (no dark variant in the `ycv_launcher` section). Colours are
still tokenised per §3 so a `.theme-dark` block can be added without touching components.

## Strategy choices

- Launcher screen scrolls as one `.scroll-area`; tab bar is `flex-shrink:0`, never `fixed`.
- Jump landing (2.5): n/a — no in-page jump navigation on this screen yet.
- C_1 ⇄ C_2 is a state swap inside the same screen (prompt composer), not a pane swap, so the
  `scrollHeight`-constant rule of 2.5 does not apply; the composer grows in place.

## History (append-only events)

- **2026-11-27** — Project created. Briefing locked: `figma-spec` / `hosted` / `320×693` /
  `PHONE_STATUS_BAR = none` / wrapper = PF App Prototype via proto-hub. Scope: launcher screen,
  scrollable, C_1 + C_2 interactive.
- **2026-11-27** — Figma MCP returned `No node could be found for the provided nodeId` after the
  first screenshot + variable read succeeded; the desktop app's active tab had moved off the file.
  Recovered by switching to the plugin-API server (`use_figma`) on page `Page 30` (`1270:135505`),
  which read the node tree, exported every icon as `SVG_STRING`, and read the background paints.
- **2026-11-27** — v1 built: `ycv-launcher-prototype.html` (hosted build, 2.0 shell) +
  `index.html` launcher (1 entry → `location.replace`). Scroll content ≈ 1600 layout px.
  Deviations from Figma, listed for design to decide (skill §8.0):
  1. Horizontal rails capped at **10 items** (Figma has 12–18) and the wide "Spooktacular" rail at
     **5** (Figma 16) — DOM weight, not a design decision.
  2. `HF_item` captions, sub-topic chips and the prompt auto-fill strings are **invented copy** —
     C_2 only shows the first row ("Daily vlog / Travel memo / De…"). Needs real strings.
  3. `bg_banner_light` uses an **image fill** ("Soft Blue and Pink Gradient Glow"); rebuilt in CSS
     from the two linear gradients (`#c6eeff→transparent`, `#ebfeff→#fdd5e7 α0`) and the two white
     radial glows (α .7 → 0). Swap in the real export if the wash must match pixel-for-pixel.
  4. Non-active Home nav icon is the design's **filled** Home recoloured grey — no outline variant
     exists in the file.
- **2026-11-27 (v2, feedback round 1)** — Six fixes from Vita:
  1. Type: `-apple-system … "SF Pro Text" / "SF Pro Display"` + `letter-spacing:.2px` on `body`
     (inherited by `button/input/textarea`). Only the nav label keeps Figma's own `-.24px`.
  2–3. Every rail now reads from `assets/images/launcher/<dir>/`; the card caption **is** the file
     stem, so no invented copy survives. Five sections replace the six placeholder ones:
     Auto Video Editing (9) · AI Shorts (6) · Beauty (9) · Music Video (9) · Photo Editing (6).
     The 5 AI Shorts `.mp4`s play over their `.webp` poster per §2.6 (queue ≤2, IO 0.5, `ended`
     replay, fullscreen guard, poster 0 / video 1 / label 2 inside `isolation:isolate`).
     Sub-topic chips also use the real file stems; `tpl()` turns one into the prompt text.
  4. HOT badge was clipped by `overflow:hidden` + the 14px corner radius → `.tile-wide` /`.tile`
     now `overflow:visible`, badge at `top:0;right:0` (Figma coords), `z-index:3`.
  5. Chips: Figma `agent_pill` has **no stroke**, only a drop shadow — the `0 0 0 1px m-blue-a40`
     ring is gone. `overflow-x:auto` was cropping the shadow → `.chips` padding is now `8px 0 6px`.
  6. AI MV tile shows `icon_ai_mv.png` (`object-fit:contain`, faint blue tint). `ai_mv.mp4` is
     deliberately **not** wired — it covered the icon. `MV_CLIP` turns it back on in one line.
  Composer attachments use `原始素材/Person 1·2.jpg`, `Product.jpg`, `Street Cone.jpg`.
  `assets/images/img-*.jpg` slots and every picsum fallback are gone.
- **2026-11-27** — Bug caught in review: `.card` and `.tile-mv .thumb` are `<span>`s, so
  `display:inline` dropped their width/height and every rail card collapsed to 0px — only the
  captions rendered. Fixed with `display:block` on both. Found only because the rendered page was
  looked at; the static checks all passed while it was broken.
- **2026-11-27** — Verification status (superseded below): automated layout checks could NOT be run. The sandbox has
  no headless browser (`npm i playwright` fails — no outbound network) and the preview panel was not
  open, so no screenshot was taken at 390×844 / 440×956 / 375×667 / 1000×760. Static checks that DID
  pass: JS parses (`node --check`), tag balance, viewport meta carries `viewport-fit=cover`,
  no root-absolute paths, no `screen.height − innerHeight`, no `position:fixed` inside the frame
  (the only two are the inset probe and `#safe-dbg`, both on `<body>`). **Everything visual is still
  unverified.**
- **2026-11-27 — Verification (v2).**
  **Claude ran:** JS parses (`node --check`); tag balance (div/section/button/span/svg/script/style);
  viewport meta carries `viewport-fit=cover`; no root-absolute paths; no `screen.height − innerHeight`;
  no `position:fixed` inside the frame (the only two are the inset probe and `#safe-dbg`, both on
  `<body>`); **every referenced asset path resolves with exact case**, including the names with
  spaces, `&` and `'` (each segment goes through `encodeURIComponent`); rendered screenshots of the
  desktop frame at 542px viewport — top of the screen and scrolled to the rails — confirming the six
  fixes and catching the `display:inline` collapse.
  **Still NOT run (no headless browser in the sandbox — `npm i playwright` has no outbound network):**
  mobile emulation at 390×844 / 440×956 DPR 3, the 375×667 unscrollable check, desktop 1000×760,
  and the `?safe` / `?top=` / `window.__insets` switch matrix.
  **User must verify on a real iPhone:** top inset on ≥3 models × (wrapper app, Safari) via `?safe`
  links + screenshots → append each row to the skill's 2.3 device table with the wrapper build
  number; bottom bar not lifted or clipped (`BOTTOM_BAR_INCLUDES_HOME_INDICATOR = true` is a
  reading of the design's 22px padding, not a measurement); AI Shorts clips play inline with posters
  first and loop; captions stay visible while a clip plays; fast scroll on the longest rail.

- **2026-11-27 (v3, feedback round 2).**
  - **Rails now mirror the Figma Template node `1291:12774` exactly** — same six sections, same
    order, same titles, same item lists, same card sizes and gaps, nothing added or dropped:
    AI Tools (12, gap 8) · *divider* · 🧙‍♀️ Get Spooktacular! (16, wide, gap 10) ·
    🕺 Dance Moves (13, gap 10, See all) · Trending 🪄👻 (18, gap 8) · Gemini Trend (10, gap 8) ·
    Holiday Season (10, gap 8). 79 cards, every one a `<name>.jpg` poster + `<name>.mp4` clip
    from `assets/images/launcher/<dir>/`. **158 / 158 files resolve, exact case.**
    Folder→section mapping: `AI Tools`, `Category_ 13601600 - 🎬 Text to video motion prompter`,
    `04_Category_ 13601645 - 🕺 Dance Moves`, `02_Category_ 13601720 - Trending 🪄👻`,
    `Category_ 13601784 - Summer Fun ☀️`, `03_Category_ 13601828 - 🫧 Aesthetic`.
    In the folders but not in Figma, so not shown: `AI Tools/Text to Video`,
    `Trending/Pumpkin Carnival`. Unused folders: `Category_ 13601833/834/835/836/837/838`,
    `assets/images/agent/`.
  - **Card geometry from Figma, not guessed.** `HF_item`: pic 90×120 r10, caption below at +5,
    SF Pro Regular 10 / `#96b0b9`, wraps (that is why Figma item heights run 137 / 149 / 161).
    `HF_item_varying_width`: pic 286×161 r10, caption **overlaid** in a 24px bar, padding 6,
    linear gradient `#000` α0 → α.3, SF Pro Text Semibold 10, white, bottom-left.
  - **Typography re-read from Figma and corrected.** The blanket `letter-spacing:.2px` from v2 was
    wrong — Figma only uses +.2 on three styles. Now per element:
    status bar 13.8/600/lh17.9/0 · credit 11/600/lh14/−.078 · composer title 15/700/**+.2** ·
    placeholder 12/400/**+.2** · chips 11/500/**+.2** · New Project & AI MV 12/600/lh14/0 ·
    tool-tile labels **9.5**/600/0 (was 8.5/500) · section titles 15/700/lh18/0 but
    **"AI Tools" alone is 14** · HF caption 10/400/0 · wide caption 10/600/0 ·
    See all 11.85/500/0 · nav 9/500/−.24. (Figma weights 590→600, 510→500.)
  - **Chips top padding fixed.** Figma `input_launcher` = title 36 → input → **+8 chips** → pb 16.
    `.composer` carried a 16px bottom padding *above* the chips, so the gap was 24 instead of 8.
    `.composer` padding-bottom is now 0; `.chips` is `8px` top, `6px` bottom (shadow room) plus a
    `10px` margin = the 16px that belongs *below* the chips. `.tiles` lost its 14px top offset.
  - **Review comments applied.** `#mv-thumb` plays `ai_mv.mp4` over `icon_ai_mv.png`
    (`MV_CLIP`; set it to `null` for icon only). Tool-tile #11 "AI MV" uses `icon_ai_mv.png`
    instead of the exported SVG. Composer attachments moved to `AI Tools/*.jpg` — the
    `原始素材/` folder no longer exists.
  - **Checks run:** JS parses; tag balance; all 158 asset paths resolve with exact case via a
    node script that evaluates the real `SECTIONS` array (the earlier regex checker gave false
    "missing" rows on emoji folder names — the checker was wrong, not the file).
    **Not yet looked at:** the rendered page for v3 — the preview panel would not open.

- **2026-11-27 (v4, feedback round 3).**
  - **Chip strings now read from Figma, not invented.** C_1 (`1278:138985`) gives the five topic
    pills; C_2 (`1278:138984`) gives the one sub-chip row Figma actually draws:
    `Video Editing ✕` → `Daily vlog` · `Travel memo` · `Destination guide` · `Kids & family` ·
    `Celebrate a monent` (Figma's own typo, left as drawn), with the prompt filling to
    "Make a daily vlog from my clips" when `Daily vlog` is picked.
    **Figma defines no sub-chips for AI Shorts / Beauty / AI Creation / Photo Editing**, so those
    topics just mark themselves and keep the other topic pills reachable — rather than inventing
    strings. The v3 lists (Travel / Family / Food …, taken from folder names) are gone.
  - **Chip states from Figma's fills and strokes:** selected topic = `#212127` fill, white text,
    1.5px `#49c6ef` stroke. Sub-chip = white fill, 1px light stroke. Selected sub-chip =
    `#49c6ef` fill, white text, 2px `#49c6ef` stroke. The C_1 topic pills keep no stroke + drop
    shadow (that was round-1 feedback and still matches the `agent_pill` default variant).
  - **Attachments moved inside the input row.** Figma C_2 puts them in `inputfield_agent / L /
    pics` — 188×24, two 40×24 thumbs, radius 6, gap 4, sitting to the right of the ⊕. They were
    a separate row above the ⊕, which does not exist in the design.
  - **Logo** → `images/launcher/img_ycvlauncher_logo.png` (475×69 shown at 117.5×16 = 4×).
    The inline SVG export stays as the `onerror` fallback.
  - **Background** → `images/launcher/bg_banner_light.png` (1280×2772 = exactly 4× of 320×693),
    replacing the CSS rebuild of the gradients and glows.
  - **Checks run:** JS parses; all four newly referenced files resolve. **Not looked at:** the
    rendered page — the preview panel would not open on this round either.
