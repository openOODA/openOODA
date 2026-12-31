# openOODA (openOODA) — Constitutional Specification, Quick Cards & Ecosystem Root

Canonical governance root of the openOODA capability-secured computing stack (zero ambient
authority, single-cycle 64-bit `CapReg64` hardware/software capabilities). This repository is
the constitution: it holds the 8 canonical Quick Cards (`cards/`), the docs semver (`VERSION`),
the consolidated 5-organization ecosystem census, and a native `.oo` self-verification surface
(`bin/openooda`) that proves every card and invariant without stubs.

## Constitutional Root (10 Mandatory Entries + `ROADMAP.md` & `spec/`)

Mandatory 10 entries: `AGENTS.md` `README.md` `VERSION` `Makefile` `ooda.pkg` `anchor.oo` `cards/` `cli/` `core/` `tests/`
(= the canonical 8-entry product blueprint **plus** `VERSION` + `cards/`), alongside [`ROADMAP.md`](ROADMAP.md) and [`spec/`](spec/01-lexical.md).

## The 9 Canonical Quick Cards (`cards/`)

Zero-bloat (8..64-line) cards served live by the `ooda` master CLI (`ooda <verb>`):

| Card | Verb | Scope |
| :--- | :--- | :--- |
| `cards/ooda.md` | `ooda ooda` | How to rapidly build, test, and adapt openOODA software |
| `cards/layers.md` | `ooda layers` | The 5-Organization Architecture Map across Desktop, Server & Mobile |
| `cards/spec.md` | `ooda spec` | `.oo` syntax, types, structs, `match`, and `ooda-standard` builtins |
| `cards/rules.md` | `ooda rules` | Power-of-2 Shape Ladder `1/2/4/8/16/32/64/128/256` & CLI laws |
| `cards/ui.md` | `ooda ui` | CLI, TUI, Desktop & Mobile UI + `ooda-theme` 26 presets & 43 tokens |
| `cards/security.md` | `ooda security` | Zero-Trust `CapReg64` `0..31` caps, `ooda-realms`, `ooda-bridge`, `ooda-sign`, `ooda-vault` |
| `cards/privacy.md` | `ooda privacy` | Zero-telemetry, PII/EXIF/SECRET scrubbing `ooda-vault`, LED & clipboard TTL gates |
| `cards/defense.md` | `ooda defense` | Active defense `ooda-firewall` IDS/canary/honeypot, DMA/DRAM/USB guards |
| `cards/ports.md` | `ooda ports` | IANA-style `400xx` OODA 4-Phase Master Port Registry & Local-Only IPC Law |

## The Canonical 5-Organization Ecosystem (78 Repos)

| Organization | Packages | Repos | Members |
| :--- | :---: | :---: | :--- |
| **Umbrella** `@openOODA` | `4` + `1` | `5` | `openOODA`, `catalog`, `install`, `website` + `.github` |
Git: Commit & push to https://git.donkey-augmented.ts.net/ (SSH :2222); weekly Tue 06:00 HST sync mirrors to GitHub.
ooda-package installs default to GitHub; override with OODA_GIT_BASE_URL / OODA_GIT_ALLOW_HOSTS.
