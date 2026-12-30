# 07 — openOODA UI Standard: openOODA HIG (`libadwaita` interop) Windows in an openOODA Tiling Shell

> **Status:** Normative UI specification (`openOODA v3.4.0`). **Next #1 priority** before converting additional Tier 1/2 apps into `.oot` Frame Pins.

## 0. Canonical Repositories
- **Written Specification:** [`openOODA/openOODA/spec/07-ui-hig-shell.md`](07-ui-hig-shell.md)
- **Theme Source of Truth & Assets:** `openOODA-system/ooda-theme` (41×2 themes + `lcars`, 82 QOI wallpapers, `theme.oot` fan-out)
- **Shared Executable UI Kit:** `openOODA-core/ooda-standard/core/app/ui/` (`theme.oo`, `widget/*`, `font/text.oo`, `layout/*`, `shell/*`)
- **Universal Declarative Frame Runtime:** `openOODA-apps/ooda-frame`
- **2D & 3D Graphics / Game Engines:** `openOODA-system/ooda-2d`, `openOODA-system/ooda-3d`
- **Desktop Tiling Shell, Settings & Idle:** `openOODA-system/{ooda-compositor,ooda-panel,ooda-settings,ooda-screensaver,ooda-boot}`

---

## 1. Architecture Split: openOODA Shell × openOODA HIG Windows

openOODA intentionally pairs **openOODA Shell outside the window** with **openOODA HIG (`libadwaita` interop) inside the window**:

| Layer | Owner | Design Language | Key Responsibilities |
| --- | --- | --- | --- |
| **Desktop Shell** | `ooda-compositor`, `ooda-panel`, `ooda-standard/.../shell/` | **openOODA Shell** | BSP tiling (`8px` gaps, `2px` active accent border, `1px` unfocused hairline), slim `28px` top bar, `Super+Alt+Space` / `Super+Space` quick-launcher & Super-Menu, 1-click live `theme.oot` / `CW_PAL_BASE` fan-out. |
| **Window Interior** | `ooda-frame` & all native `.oo` GUI apps | **openOODA HIG (`libadwaita` interop)** | `6/12/18/24px` spatial rhythm, `HeaderBar`, adaptive `NavigationSplitView`, `12px` `BoxedList` / `PreferencesGroup` cards, anti-aliased `UiFont`, WCAG contrast, and visual parity with Flathub Bazaar GTK4/`libadwaita` apps. |

---

## 2. Spatial Grid, Corner Radii & Density Metrics

All geometry derives from a strict **`6px` base spatial unit**:

- **Spacing Scale:**
  - `6px`: tight inline icon/label gaps, row control spacing, Trust Pill gaps
  - `12px`: card internal padding (`BoxedList`), pane gutters, `HeaderBar` horizontal padding
  - `18px`: vertical spacing between `PreferencesGroup` / section blocks
  - `24px`: outer page / `Clamp` margins on standard/wide viewports
- **Corner Radii (COSMIC / `libadwaita` aligned via `widget/style.oo`):**
  - `12px`: cards, `BoxedList`, `PreferencesGroup`, modal dialogs, image stages
  - `8px`: buttons, text entries, tabs, sidebar active selection pills, keypad keys
  - `999px` (full pill): status badges, capability Trust Pills (`[FsRead, Env]`), switches, `Toast` pills
- **Standard Component Heights:**
  - `HeaderBar`: `46px` (`38px` in compact/embedded `< 420px` Frame tiles)
  - `ActionRow`: `48px` (`36px` in compact density / dense data tables)
  - `Button` / `Entry`: `34px` (`min-width: 34px` for square icon buttons)
  - `MorphStrip` (`Ctrl+M` inline bar): `32px`
  - `Footer` / Key-Hint Bar: `26px`
- **Density Multipliers (`UiStyle`):** `Compact` (`0.85×`), `Comfortable` (`1.0×` default), `Spacious` (`1.15×`).

---

## 3. Typography Hierarchy & Anti-Aliased Rendering

1. **Mandatory Anti-Aliased `UiFont`:** Every desktop/Wayland/VMO GUI MUST render text with `ooda-standard/core/app/ui/font/text.oo` (`UiFont` + `sfnt.oo`/`glyf.oo`) scaled to the output DPI.
   - The `5×7` bitmap font (`font5x7.oo`) is permitted **only** as an early-boot/headless fallback when no `.ttf` file is available — **never** as the default desktop UI presentation.
   - **Interim Apache-2.0 Font Pairing (`/system/share/fonts/`):** Ship **`Open Sans`** (UI sans — Apache-2.0, already on host at `/usr/share/fonts/open-sans/OpenSans-{Regular,Semibold,Bold}.ttf`) + **`Roboto Mono`** (or **`Droid Sans Mono`** — Apache-2.0 monospace) until replaced by openOODA's own typeface.
   - **Long-Term In-House Typeface:** **`Boyd` Typeface Family** (`Boyd Sans`, `Boyd Mono`, `Boyd Display`, `Boyd Symbols` in `ooda-theme/fonts/boyd/`, built via pure-`.oo` `boyd-ttf` with `UPEM=1024`, high x-height, tabular numerals, and `1.5px` HIG symbolic icons) to replace the interim Apache-2.0 fonts.
2. **openOODA HIG Type Scale (`1.0×` scale):**

| Role | Size | Weight | Line Height | Usage |
| --- | --- | --- | --- | --- |
| `Title 1` | `24px` | Bold | `1.2` | Hero readouts (`CalcDisplay` result), `StatusPage` splash |
| `Title 2` | `20px` | Bold | `1.25` | Page headings, empty/error `StatusPage` title |
| `Title 3` | `16px` | SemiBold | `1.3` | Pane section titles |
| `Heading` | `14px` | Bold | `1.35` | `HeaderBar` title, `PreferencesGroup` header |
| `Body` | `13px` | Regular | `1.4` | Default UI copy, `ActionRow` titles, wrapped text |
| `Caption` | `11px` | Regular | `1.35` | `HeaderBar` subtitle, `ActionRow` subtitle, Trust Pills, hints |
| `Mono` | `12px` | Regular | `1.4` | Tables, `HEX/BIN/OCT` readouts, logs, code, terminal panes |

---

## 4. Semantic Color Tokens & Accessibility (WCAG)

All colors resolve live from **`ooda-theme`** (`~/.openooda/theme.oot` on host Linux; `CW_PAL_BASE` from `ooda-compositor` on `ooda-os`) when `theme=system` is set:

- **10 Canonical Semantic Slots:**
  - Surfaces: `window_bg`, `view_bg`, `card_bg`, `headerbar_bg`, `popover_bg`
  - Chrome & Text: `border` (subtle hairline), `fg` (primary text), `muted` (secondary text/icons), `accent` (focus ring, suggested action, active selection)
  - Status: `success`, `warning`, `error`
- **Hard Accessibility Invariants:**
  - Normal `Body` / `Mono` / `Caption` text contrast against its background surface MUST be **`>= 4.5:1`** (WCAG AA).
  - Large display (`Title 1`/`Title 2`) and interactive borders/focus rings MUST be **`>= 3.0:1`**.
  - Keyboard focus ring: **`2px` solid `accent`** with `2px` inner/outer contrast separation.
  - Never encode status by color alone — always pair status color with an icon or text token (`ONLINE`, `ERR`, `[PINNED]`).

---

## 5. Canonical `libadwaita` Primitives & `.oot` Frame Mapping

Every `.oot` Frame Pin and native app composes from these canonical primitives:

1. **`HeaderBar`:** Centered title + optional subtitle; left slot for `< Back` / view switcher / sidebar toggle; right slot for capability **Trust Pills** (`[FsRead, Env]`), `[PINNED]` badge, and primary action button.
2. **`NavigationSplitView` (`split_h`):** `220–260px` sidebar (`places` / `tabs` / `nodes`) + fluid content area. Automatically collapses to stacked `split_v` below `540px` width (or `360px` micro-tile threshold) with zero horizontal clipping.
3. **`BoxedList` / `PreferencesGroup`:** Elevated `card_bg` container (`12px` radius, `1px` `border` hairline, `1px` internal dividers) hosting `ActionRow` items (leading icon, title/subtitle, trailing value/switch/chevron).
4. **`Clamp`:** Centers single-column reading/settings/form content at `max-width: 680px` so ultrawide monitors (`3440×1440`) remain ergonomic.
5. **`StatusPage`:** Centered icon + `Title 2` + `muted` explanation + primary pill CTA for empty directories, missing files, or refused capabilities.
6. **`ToastOverlay`:** Bottom-center `999px` pill notification (`Pinned`, `Copied`, `Morphed`), auto-dismissing without stealing focus.
7. **`Banner` / `InlineBar`:** Full-width top strip for capability-escalation refusals (`caps=` blocked) or the `Ctrl+M` live AI morph prompt bar.
8. **Specialized Frame Panes:** `DataTable` (aligned mono columns + sort/filter), `CalcDisplay` (`Title 1` readout + `Mono` `HEX/BIN/OCT` chips), `ControlsGrid` (`8px` rounded key/action buttons), `ImageStage` (`12px` clipped `fit=contain` QOI/PNG/BMP/PPM), `ChartCard` (sparkline/bar inside `card_bg`), and `TerminalPane`.

---

## 6. Strict Containment, Clipping, Ellipsis & Word-Wrap Invariants

- **Hard Per-Pane Clip Rect:** Every draw call MUST clip strictly to the owning pane's interior bounds (`[pane.x + pad, pane.y + pad, pane.w - 2*pad, pane.h - 2*pad]`). Zero glyphs or pixels may bleed into sibling panes, borders, `HeaderBar`, or `Footer`.
- **Single-Line Truncation (`...`):** `HeaderBar` titles, `ActionRow` titles, tab labels, and `DataTable` cells MUST truncate overflowing text with `...` (`ui_text_fit` / `fc_draw_text_ellip`).
- **Multi-Line Word-Wrap:** `terminal`, `editor`, `inspector`, and `StatusPage` body paragraphs MUST wrap cleanly at word boundaries within available column width (`ui_text_wrap_lines` / `fc_draw_text_wrap`).

---

## 7. Keyboard-First Navigation & Standard Shortcuts

| Shortcut | Action | Scope |
| --- | --- | --- |
| `Super+Alt+Space` | Open Applications Launcher | openOODA Shell |
| `Super+Space` | Open Super-Menu / Cheatsheet | openOODA Shell |
| `Tab` / `Shift+Tab` | Move `2px` `accent` focus ring | Window / Frame |
| `Ctrl+M` | Toggle `MorphStrip` (`ooda-inference morph-frame`) | `ooda-frame` |
| `Ctrl+P` | Pin / Unpin current `.oot` Frame | `ooda-frame` |
| `Ctrl+F` / `/` | Focus search / filter bar | Window / Frame |
| `Ctrl+,` | Open Preferences (`ooda-settings`) | Window |
| `Ctrl+Q` / `Esc` | Close window / dismiss dialog or toast | Window / Frame |

---

## 8. Optional `lcars` Theme Preset

A Star Trek **LCARS** look is supported purely as an **opt-in `lcars` preset in `ooda-theme`** (warm amber/peach/lavender/cyan palette + optional elbow header accent when `theme=lcars`). All openOODA HIG spacing (`6/12/18/24px`), `UiFont` readability, WCAG contrast, adaptive collapse breakpoints, and pane clipping invariants remain enforced.

---

## 9. Ecosystem App Split & Visual Verification Gate

1. **App Consolidation Boundary:**
   - **5 Core Native Apps:** `ooda-frame`, `ooda-software`, `ooda-terminal`, `ooda-files`, `ooda-camera` (plus `ooda-dashboard` in `openOODA-system/` as the `localhost:9090` Cockpit service).
   - **Frame Pins (`.oot`):** Tier 1 (`calculator`, `clock`, `calendar`, `screenshot`) and Tier 2 (`photos`, `media` over `mcode` codecs, `passwords` over `ooda-vault`, `flasher`, `remote`, lightweight `notepad`).
   - **Third-Party / Compatibility:** `ooda-realms` for AppImage/`apppak`/containers/Flatpak isolation, and **Flathub Bazaar** for browsers/PWAs, LibreOffice/OnlyOffice, chat, IDEs, Steam, and heavy creative suites.
2. **Mandatory Visual Gate (before retiring any app into a Frame Pin):** Every updated widget/frame must be rendered and visually inspected across **4 viewport sizes** (`320×480` micro-tile, `640×400` half-tile, `960×540` standard, `1920×1080` wide) in both **dark** and **light** `ooda-theme` presets with zero text overlap, zero clip overflow, and verified `...` / word-wrap behavior.

---

## 10. Full Cross-Repo UI Integration Contract

Every UI-touching repository integrates through **one unbroken pipeline** (`ooda-theme` → `ooda-standard` → Shell/Apps) with zero duplicated theme tables, spacing constants, or ad-hoc chrome:

| Repo | Integration Role | Required Changes / Contract |
| --- | --- | --- |
| **`ooda-theme`** | Canonical theme & wallpaper authority | Owns all 41×2 palettes (+ `lcars`), 82 QOI wallpapers, and atomic `~/.openooda/theme.oot` / `theme.resolved.oot` writes; no app may fork or hardcode separate theme tables. |
| **`ooda-standard`** | Single shared openOODA HIG + openOODA Shell UI kit | `core/app/ui/` implements the canonical `HeaderBar`, `NavigationSplitView`, `BoxedList`, `ActionRow`, `Clamp`, `StatusPage`, `ToastOverlay`, `Banner`, `UiStyle` (`6/12/18/24px`, `12/8/999px` radii, density), anti-aliased `UiFont`, WCAG contrast check, and `shell/*` models. |
| **`ooda-compositor`** | openOODA BSP tiling + live theme/DPI fan-out | Enforces `8px` tile gaps, `2px` active `accent` border / `1px` unfocused hairline, and broadcasts live 10-slot `CW_PAL_BASE` + DPI/density updates to all connected `x86_64-openooda` VMO clients. |
| **`ooda-panel`** | Slim `28px` bar + Launchers | Uses `ooda-standard` HIG pills/cards and live `ooda-theme` tokens for the `28px` top bar, `Super+Alt+Space` Apps Launcher, and `Super+Space` Super-Menu. |
| **`ooda-settings`** | openOODA HIG Control Center | Uses `NavigationSplitView` + `PreferencesGroup` + `Clamp(680)` for Appearance/Theme/Density/Wallpaper, writing `~/.openooda/theme.oot` and triggering live fan-out. |
| **`ooda-frame`** | Universal `.oot` Frame runtime | Replaces its v0.2.0 `5×7` square bootstrap painter with `ooda-standard/core/app/ui/` openOODA HIG widgets, `UiFont`, and live `ooda-theme` sync (optionally accelerated by `ooda-2d` / `ooda-3d`). |
| **`ooda-2d`, `ooda-3d`** | Shared 2D/3D graphics engines | Provide SDF rounded rects, Bezier paths, sprites, and 3D viewports for `ooda-frame`, DE effects, and `openOODA-games`. |
| **`ooda-software`, `ooda-files`, `ooda-terminal`, `ooda-camera`** | Core native apps | Consume `ooda-standard/core/app/ui/` + `ooda-theme` directly (`theme=system` live reload, matching `HeaderBar`, `BoxedList`, focus rings, and zero repo-local theme overrides). |
| **`ooda-screensaver`, `ooda-boot`** | Idle, lock & boot chrome | Sync accent/surface tokens from `ooda-theme` and obey `ooda-standard/core/app/ui/shell/idle_fsm.oo` (and lock/clipboard-burn invariants). |

---

## 11. Backend-Agnostic TUI / SSH Mode & Universal Default Install

1. **`ooda-frame` TUI / SSH Backend (`--tui`):**
   - `ooda-frame run <file.oot>` automatically renders **openOODA HIG GUI** when Wayland / `ooda-os` is active, and falls back seamlessly to an **ANSI/Unicode TUI** over SSH/headless TTY using `ooda-theme` SGR tokens (honoring `NO_COLOR`).
   - `terminal` panes in `.oot` support launching and embedding interactive CLI/TUI tools cleanly inside both GUI and TUI sessions.
2. **Universal Default Install (`ooda-install`):**
   - Every host (desktop, headless server/CI, or Windows) receives the same clean core bundle:
     - **Toolchain:** `ooda`, `ooda-compiler`, `ooda-runtime` (full archive pack: `core`, `pqc`, `openooda`, `win64`, `nostd`), `ooda-standard`, `ooda-package`, `ooda-verify`, `ooda-language`.
     - **UI, Themes & Apps:** `ooda-theme`, `ooda-frame` (GUI+TUI + starter `.oot` pins), `ooda-software`.
     - **Graphics & Game Engines:** `ooda-engine` (`@openOODA-core`, folded 2D/3D/4D/voxel simulation) ready out of the box for building 2D/3D apps & games.
     - **Networking & Mesh:** `ooda-connect` (forward-secret OOH2 ssh/scp/sftp/services + OOM2 mesh/quorum/DNS/relay, OOCAP1-gated).
   - **Optional Add-On Profiles:** `--desktop` (`ooda-terminal`, `ooda-files`, `ooda-camera`, `ooda-settings`, `ooda-vault`), `--ai` (`ooda-inference`), `--os` (`ooda-os.iso` + `ooda-flasher`), and `--pkg ooda-bridge` (**Brainstem** gateway atop `ooda-bus` **Spine**).
