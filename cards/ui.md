# ui.md — CLI, TUI, Desktop & Mobile UI + `ooda-theme` Quick Card (`ooda ui`)

1. **`ooda-theme` Engine (26 Built-In Themes + Circadian Dark/Light Auto-Switching)**:
   - **7 Classic Presets**: `ooda` (flagship Option-B palette, `ooda-dark` alias), `minimax` (default studio slate), `1982` (retro CRT amber/green phosphor), `nord`, `dracula`, `cyberpunk`, `plain`.
   - **12 Monthly + 7 Holiday Presets** (auto-selected via RTC when `theme = auto` in `~/.openooda/theme.oot`):
     `frost` `amethyst` `thaw` `bloom` `meadow` `solstice` `mirage` `amber` `equinox` `ember` `hearth` `solitude` + `nova` `lantern` `sakura` `sol` `spooky` `harvest` `yule`.
   - **Overrides**: `OODA_THEME=<name>`, `OODA_MODE=dark|light|auto`, `OODA_BORDER=round|sharp|double|ascii`, `OODA_MOTIF=auto|none|aurora|synthgrid|waves|cosmos|matrix|plasma|radar|crt`, `OODA_FX=off|subtle|arcade`, `OODA_MOTION=off|reduced|live`, `OODA_REDUCED_MOTION=1`, `PRIVACY_BLACKOUT=1`, `NO_COLOR=1`.

2. **43 Canonical Semantic Tokens (Never Hardcode Raw ANSI/Hex in Apps/Tools!)**:
   - **UI (`8`)**: `ui_bg`, `ui_fg`, `ui_surface`, `ui_border`, `ui_border_accent`, `ui_muted`, `ui_dim`, `ui_accent`.
   - **Status (`4`)**: `status_success`, `status_warning`, `status_error`, `status_info`.
   - **Syntax (`9`)**: `syntax_keyword`, `syntax_string`, `syntax_number`, `syntax_type`, `syntax_fn`, `syntax_var`, `syntax_comment`, `syntax_op`, `syntax_punct`.
   - **Diff (`4`) & Match (`4`)**: `diff_added`, `diff_removed`, `diff_context`, `diff_header`, `match_hit`, `match_path`, `match_line_num`, `match_col_num`.
   - **Shell (`5`) & Log (`5`)**: `shell_prompt`, `shell_builtin`, `shell_host_bin`, `shell_nav`, `shell_intent`, `log_trace`, `log_debug`, `log_info`, `log_warn`, `log_error`.
   - **Layer (`4`)**: `layer_root`, `layer_core`, `layer_system`, `layer_apps`.

3. **`ooda-interface` Declarative Scene Tree (1 `.oot` Scene -> 4 Surfaces)**:
   - **Surfaces**: One declarative `.oot` scene tree renders to four backends: `tui` (terminal), `gui` (Wayland desktop), `wui` (wearable), `vui` (vehicle/head-up).
   - **HiDPI & Anti-Aliasing (`ooda-standard v2.27.0`)**: Negotiates `wp_fractional_scale_v1` (Q120) + `wp_viewporter` physical pixel buffers (`UiCanvas` physical `buf_w`/`buf_h` + `scale_120`, `OODA_UI_SCALE` integer fallback), 12-bit linear-light sRGB LUT alpha blending, capsule-SDF/rounded-rect AA strokes, Q8 bilinear image scaling, and TrueType SDF/supersampled glyph rasterization from `~/.openooda/cache/ooda-ui-{sans,mono}.ttf`.
   - **Scene Motif / FX Tokens**: `ooda-theme v1.2.0` resolves theme-paired integer shaders (`aurora`, `synthgrid`, `waves`, `cosmos`, `matrix`, `plasma`, `radar`, `crt`), contrast-guarded background ramps (`ramp_lo`, `ramp_hi`), `fx` (`off|subtle|arcade`), and `motion` (`off|reduced|live`) across CLI/TUI, CSS (`--ooda-motif`/`--ooda-fx`/`--ooda-ramp-{lo,hi}`), and `~/.openooda/generated/ooda-screensaver.oot` (with `OODA_REDUCED_MOTION=1`, `PRIVACY_BLACKOUT=1`, and `NO_COLOR=1` clamps).
   - **Bit Depth**: Selectable color depth `2/4/8/16/32/64/128/256/512`-bit per surface.
   - **Refresh**: Uncapped VRR rendering at `60/120/144/240/360/512+` Hz; apps declare a floor, the compositor schedules the ceiling.
   - **Accessibility (Mandatory)**: Every scene compiles a semantic accessibility tree bridged to the `ooda-portal a11y` bus, ships colorblind LUTs, and supports motor-assist and audio-radar profiles.

4. **`ooda-engine` Game & Simulation Engine (4 Pipelines + Netlock + Mind Bridge)**:
   - **Pipelines**: `core-vm` (deterministic fixed-point VM), `2d-pixel` (true 2D fixed-point coordinates, parallax tiles, integer AABB hitbox/hurtbox solver), `grid-sim` (cellular/agent simulation), `3d-space`/`3d-voxel` (bounded volumetric scenes).
   - **Procgen**: Seeded procedural generation (`RandCap`) shared by all pipelines; identical seed -> bit-identical world.
   - **Netlock**: 3-tier lock over the `ooda-network` fabric — tier-1 state hash, tier-2 input ledger, tier-3 replay attestation — with `<50us` 8-frame arena rollback and a 4-layer zero-trust anti-cheat stack.
   - **Mind Bridge**: Multimodal AI NPC bridge via `ooda-inference` (local inference) and `ooda` (tool-using agents).

5. **CLI / TUI / Desktop / Mobile / Hardware RGB Surface Rules**:
   - **CLI / TUI (`ooda-theme`)**: Degrade gracefully from 24-bit TrueColor -> 256 -> 16 -> `NO_COLOR`; support `--json` for machine output; use `ooda-theme` subcommands (`table`, `dialog`, `prompt`, `progress`, `figure`, `glyph`, `mascot`).
   - **Desktop (`@openOODA-system`) & Mobile Touch**: Require `WindowCap`/`FrameCap`; support responsive layout down to mobile viewports, `ooda-panel osk` virtual keyboard (+ agent HUD), `ooda-compositor gesture`/`autorotate`, `ooda-screensaver v5.14.0` (51-scene screensaver & locker with default `palette = "ooda-theme"` live palette sync, `active = "auto"` motif-scene mapping, and pure `#000000` / blackout preservation), and `ooda-portal a11y` accessibility tree.
   - **Desktop & Game Feedback UI**: COSMIC desktop apps MUST include `Help -> Send Feedback...` (`app_menu.oo` `modal_kind == 3` -> `fb_modal.oo`) with category chips (`Bug`/`UX`/`Idea`/`Praise`), rating `1..5`, live scrubbed `.oot` preview, `Save .oot`, and `Open Issue`/`Open Discussion`; games and custom canvases expose lightweight Pause Menu feedback without ambient caps.
   - **Hardware RGB Peripheral Sync (`ooda-hardware`)**: Syncs RGB keyboards, mice, chassis LEDs, and `/sys/class/leds` (`HidCap` + `UsbCap`) to the active `ooda-theme` palette (`ooda-hardware rgb sync`, `devices`, `effect static|breathe|wave|reactive|status`, `set <token|hex>`, `brightness`, `off`).

6. **Frame-First GUI Unification (`ooda-frame` + `ooda-standard/core/app/ui/native/kit.oo`)**:
   - **Every user-facing GUI is a Frame**: Desktop apps, tools, and applets ship as `ooda-frame` views/pins (hosted in floating or tiled compositor windows with universal `Min / Max / Float-Tile / Close` chrome).
   - **Single Canonical Button & Card Format (Omarchy + GNOME)**: All pure-native UIs (`ooda-frame`, `ooda-theme`, `ooda-panel`, `ooda-compositor`) MUST import `ooda-standard/core/app/ui/native/kit.oo` (`ui_n_card`, `ui_n_btn`, `ui_n_btn_var`, `ui_n_tab_bar_ind`) and live 11-slot `CW_PAL_BASE` tokens (`ui_n_pal`). Never draw flat unstyled rectangles or hardcode hex colors.
   - **Agent Blueprint**: Read `ooda-apps/ooda-frame/AGENTS.md` before building any new GUI frame.

7. **Omarchy DE Parity & Live `ooda-theme` `op 29` Integration**:
   - **Top Bar (`waybar/config.jsonc` & `style.css`)**: `height = 26` (DPI-scaled), persistent workspaces `1..5` ALWAYS in fixed ascending numerical order (never reordering active workspace to the far left), `#workspaces button.empty` muted (`pn_pal(va, 5)`), active workspace accented + underlined (`pn_pal(va, 6)`), `margin-left/right = 8`.
   - **Tiling & Animations (`hypr/looknfeel.conf`)**: `gaps_in = 5`, `gaps_out = 10` (DPI-scaled), `border_size = 2` (`cm_pal(st, 6)` active, `cm_pal(st, 3)` inactive), `easeOutQuint` (`1 - (1 - t)^5`) cubic/quintic window & workspace motion.
   - **Content-Fitted Walker Popups (`walker/style.css`)**: `padding = 20px`, `border = 2px`, dynamic `PN_OVR_W_OUT`/`PN_OVR_H_OUT` per mode so popups (`POWER MENU` `280x244`, `openOODA` `300x356`, `APPEARANCE` `300x164`, `WELCOME` `640x360`, `SESSION LOCKED` `420x340`) fit tightly with zero dead space.
   - **Live `ooda-theme` Registry (`op 29` subcodes `11..15`)**: `ooda-compositor`, `ooda-panel`, and `ooda-frame` read the 41 built-in `/system/themes/*.oot` presets (`op 29` sub `12`/`13`) and switch by slug (`sub 11`) or index (`sub 2`) with automatic `CW_PAL_BASE` + `.qoi` wallpaper reload.
