# 09 — Platform Support Tiers (`openooda`, `linux`, `windows`)

Canonical 3-tier platform support matrix for the product repositories in
private `@openOODA-private`, plus the public `@openOODA` repos (`openOODA`,
`catalog`, `install`, `website`). `@core`, `@system`, `@apps`, and `@games`
are package groups, not git organizations.

Enforced via per-package `ooda.pkg` (`targets=`), `Makefile` `targets-law`,
and `openOODA/catalog` (`core/cat_targets.oo`, `index`, `layers/*/*/manifest`,
`SHA256SUMS`).

---

## Tier Definitions

| Tier | `ooda.pkg` `targets=` | Publish & Runtime Policy |
|---|---|---|
| **Tier 1 — First-Class Cross-Platform** | `openooda,linux,windows` | Native `x86_64-openooda` ELF64, static `0 NEEDED`/`0 INTERP` `x86_64-linux` ELF64 (Fedora & GNOME OS), and `x86_64-w64-mingw32` PE32+ `.exe` (Windows 11). Public Windows releases use `--deterministic` (not `--morph-stealth`) to avoid SmartScreen/Defender false positives, signed with Cat-5 `ooda-sign` + SPDX/CBOM. |
| **Tier 2 — Linux + openOODA Native** | `openooda,linux` | Native `x86_64-openooda` ELF64 and static `0 NEEDED`/`0 INTERP` `x86_64-linux` ELF64 (Fedora & GNOME OS). No Windows `.exe` target. |
| **Tier 3 — openOODA OS Internals** | `openooda` *(+ `tier=os-internal`)* | Bare-metal OS kernel, bootloader, drivers, init, bus, and desktop shell. Not published as Fedora, GNOME OS, or Windows 11 user packages. Makefiles retain `--target x86_64-linux` strictly for host CI unit tests. |
| **Meta / Registry / Docs** | *(varies)* | `openOODA` (spec & governance), `catalog` (`openooda,linux,windows` registry CLI), `website` (docs & download portal). |

---

## Repository Assignment (67 Repos)

### Tier 1 (`targets=openooda,linux,windows` — 46 Repos)
- **Core Toolchain & Bootstrap (11 non-ORE + 5 ORE):**
  `install`, `ooda`, `ooda-compiler`, `ooda-runtime`, `ooda-standard`,
  `ooda-package`, `ooda-language`, `ooda-verify`, `ooda-sign`, `ooda-bridge` *(Brainstem)*,
  `ooda-version` *(+ AI, Loop & Simulation: `ooda-facts`, `ooda-database`, `ooda-engine`,
  `ooda-forge`, `ooda-loop`, `ooda-simulation`)*.
- **User Apps (14):**
  `ooda-calendar`, `ooda-clock`, `ooda-files`, `ooda-flasher`, `ooda-frame`,
  `ooda-notepad`, `ooda-ocode`, `ooda-passwords`, `ooda-photos`, `ooda-remote`,
  `ooda-screenshot`, `ooda-software`, `ooda-studio`, `ooda-terminal`.
- **Engines & Games (5):**
  `ooda-corsair` (`ooda-simulation` is in `@core`; `ooda-2d`/`3d`/`4d` folded into `ooda-simulation`).
- **Cross-Platform Security, Mesh & Utility (10):**
  `ooda-archive`, `ooda-connect`, `ooda-dashboard`, `ooda-os` *(host ISO
  builder/verifier/smoke-gate)*, `ooda-screensaver`, `ooda-shell`,
  `ooda-theme`, `ooda-tools`, `ooda-vault`, `ooda-web`.

### Tier 2 (`targets=openooda,linux` — 8 Repos)
`ooda-flathub`, `ooda-realms`, `ooda-filesystem`, `ooda-portal`, `ooda-health`,
`ooda-hardware`, `ooda-network`, `ooda-firewall`.

### Tier 3 (`targets=openooda`, `tier=os-internal` — 10 Repos)
`ooda-boot`, `ooda-kernel`, `ooda-drivers`, `ooda-firmware`, `ooda-start`,
`ooda-bus` *(OS-internal Spine)*, `ooda-compositor`, `ooda-panel`, `ooda-authority`, `ooda-settings`.

### Meta / Docs / Registry (3 Repos)
`openOODA`, `catalog`, `website`.
