# openOODA (openOODA) — Constitutional Specification, Quick Cards & Ecosystem Root

Canonical governance root of the openOODA capability-secured computing stack (zero ambient
authority, single-cycle 64-bit `CapReg64` hardware/software capabilities). This repository is
the constitution: it holds the 9 canonical Quick Cards (`cards/`), the docs semver (`VERSION`),
and the 2-organization census. Product source lives in `openOODA-private`. Tailscale Forgejo
(`git.donkey-augmented.ts.net`, SSH port 2222) is the primary git server. GitHub is a one-way
Tuesday mirror.

## Constitutional Root

This docs repository holds `AGENTS.md`, `README.md`, `VERSION`, `Makefile`, `LICENSE`, `LEGACY.md`,
[`ROADMAP.md`](ROADMAP.md), `SECURITY.md`, `THREAT_MODEL.md`, `TRADEMARKS.md`, `cards/`, and
[`spec/`](spec/01-lexical.md). It does not build a binary. Product repos keep the 8-entry blueprint
(`AGENTS.md`, `README.md`, `Makefile`, `ooda.pkg`, `anchor.oo`, `cli/`, `core/`, `tests/`).

## The 9 Canonical Quick Cards (`cards/`)

Zero-bloat (8..64-line) cards served live by the `ooda` master CLI (`ooda <verb>`):

| Card | Verb | Scope |
| :--- | :--- | :--- |
| `cards/ooda.md` | `ooda ooda` | How to rapidly build, test, and adapt openOODA software |
| `cards/layers.md` | `ooda layers` | 2 git organizations, 4 package groups, and the port map |
| `cards/spec.md` | `ooda spec` | `.oo` syntax, types, structs, `match`, and `ooda-standard` builtins |
| `cards/rules.md` | `ooda rules` | Power-of-2 Shape Ladder `1/2/4/8/16/32/64/128/256` & CLI laws |
| `cards/ui.md` | `ooda ui` | CLI, TUI, Desktop & Mobile UI + `ooda-theme` 26 presets & 43 tokens |
| `cards/security.md` | `ooda security` | Zero-Trust `CapReg64` `0..31` caps, `ooda-realms`, `ooda-bridge`, `ooda-sign`, `ooda-vault` |
| `cards/privacy.md` | `ooda privacy` | Zero-telemetry, PII/EXIF/SECRET scrubbing `ooda-vault`, LED & clipboard TTL gates |
| `cards/defense.md` | `ooda defense` | Active defense `ooda-firewall` IDS/canary/honeypot, DMA/DRAM/USB guards |
| `cards/ports.md` | `ooda ports` | IANA-style `400xx` OODA 4-Phase Master Port Registry & Local-Only IPC Law |

## The 2-Organization Ecosystem

Git organizations in use are `@openOODA` (public) and `@openOODA-private` (private).
`@core`, `@system`, `@apps`, and `@games` are package groups inside `openOODA-private`.
They are not git organizations. `openOODA-core`, `openOODA-system`, `openOODA-apps`, and
`openOODA-games` are retired and each contain only a `.github` profile.

| Home | Count | Members |
| :--- | :---: | :--- |
| **Public** `@openOODA` | `5` repos | `openOODA`, `catalog`, `install`, `website`, `.github` |
| **`@core`** | `16` packages | `ooda`, `ooda-bridge` *(Brainstem)*, `ooda-facts`, `ooda-compiler`, `ooda-database`, `ooda-engine`, `ooda-forge`, `ooda-language`, `ooda-loop`, `ooda-package`, `ooda-runtime`, `ooda-sign`, `ooda-simulation`, `ooda-standard`, `ooda-verify`, `ooda-version` |
| **`@system`** | `29` packages | Kernel & Hardware (`7`): `ooda-archive`, `ooda-boot`, `ooda-drivers`, `ooda-firmware`, `ooda-hardware`, `ooda-kernel`, `ooda-realms`; Daemons & Security (`7`): `ooda-authority`, `ooda-bus` *(Spine)*, `ooda-connect`, `ooda-filesystem`, `ooda-firewall`, `ooda-health`, `ooda-tools`; Network, Shell, OS & Desktop (`15`): `ooda-compositor`, `ooda-dashboard`, `ooda-greeter`, `ooda-linux`, `ooda-network`, `ooda-os`, `ooda-panel`, `ooda-portal`, `ooda-screensaver`, `ooda-settings`, `ooda-shell`, `ooda-start`, `ooda-theme`, `ooda-vault`, `ooda-web` |
| **`@apps`** | `18` packages | `ooda-calculator`, `ooda-calendar`, `ooda-camera`, `ooda-chat`, `ooda-clock`, `ooda-files`, `ooda-flasher`, `ooda-flathub`, `ooda-frame`, `ooda-notepad`, `ooda-ocode`, `ooda-passwords`, `ooda-photos`, `ooda-remote`, `ooda-screenshot`, `ooda-software`, `ooda-studio`, `ooda-terminal` |
| **`@games`** | `6` packages | `ooda-capella`, `ooda-corsair`, `ooda-island`, `ooda-parcel`, `ooda-ski`, `ooda-voxel` (`ooda-simulation` stays in `@core`) |

**Fleet Census**: `69` active product packages (`16` core + `29` system + `18` apps + `6` games),
all in `openOODA-private`, including `ooda-ocode` and not `ooda-code`. Plus `4` retired product
repos still present (`ooda-2d`, `ooda-3d`, `ooda-4d`, `ooda-interface`) and `1` private `.github`
= `74` private repos. Plus `5` public repos = `79` repos in the two live organizations.

## Spine (`ooda-bus`) vs. Brainstem (`ooda-bridge`) Architectural Law

- **Spine (`ooda-bus`, package group `@system`, Tier 3)**: OS-internal, high-trust hardware, kernel, and
  system-daemon IPC inside one openOODA machine (display, audio, power, thermal, GPU BARs, IOMMU,
  portal, firewall, health, local OS settings/daemon IPC).
- **Brainstem / Blood-Brain Barrier (`ooda-bridge`, package group `@core`, Tier 1)**: Portable user-space
  translator/router sitting on top of the spine (and standalone on non-openOODA Linux), owning
  external/foreign/AI/container/network protocols (`ooda-loop` <-> `ooda-facts` Knowledge Carts,
  `ooda-engine`, `ooda-forge`, MCP, warm LSP via `ooda-language`, coding CLIs `devin`/`mcode`/
  `vibe`/`grok`, container services `ollama:11434`/`comfyui:8188`/`invokeai:9091` [avoiding Fedora
  Cockpit `:9090`], and multi-host transport via `ooda-connect`/`--mesh`/SSH/Tailscale) with
  `IFC 0..3` taint latch and `ooda-vault` secret redaction.
- **`400xx` OODA 4-Phase Master Port Registry ([`cards/ports.md`](cards/ports.md), `ooda-standard/net/ports_grp/ports.oo`)**:
  `4001x` **Observe** (`40010` `ooda-dashboard`, `40011` `ooda-health`/`seat0-status`, `40012` `ooda-facts`, `40013` reserved `ooda-monitor`/`ooda-audit`, `40014` `ooda-database` [`127.0.0.1` default]);
  `4002x` **Orient** (`40020` `ooda-bridge` optional TCP, `40021` `ooda-connect daemon` [`:443` stealth TLS option], `40022` `ooda-connect mesh`, `40023` `ooda-connect relay`, `40024` `ooda-connect dns`, `40025` `ooda-language` optional TCP);
  `4003x` **Decide** (`40030` `ooda-engine`, `40031` `ooda-engine` mesh worker, `40032` `ooda-forge`, `40033` reserved `ooda-loop`);
  `4004x` **Act** (`127.0.0.1`-only default: `40040` `ooda-portal`, `40041` `ooda-realms`, `40042` `ooda-settings`, `40043` `ooda-ocode`, `40044` `ooda-frame`).
  Local-only IPC (`ooda-bus` VMO/`AF_UNIX`, `~/.openooda/run/bridge.sock`, `~/.openooda/run/ooda-language.sock`) never binds ambient TCP.
- Retired names (`ooda-mcp-bridge`, `ooda-llama`, `oollama`, `ooda-inference`, `ooda-knowledge`,
  `ooda-cartridge`, `ooda-ore`, `ooda-torch`, `ooda-container`, `ooda-interface`, `ooda-2d`, `ooda-3d`, `ooda-4d`, `ooda-code`)
  must not be wired as new targets; use `ooda-bridge`, `ooda-engine` / `ollama`, `ooda-facts`,
  `ooda-ocode`,
  `ooda-loop`, `ooda-forge`, `ooda-realms`, `ooda-frame`, and `ooda-simulation` respectively.

## Power-of-2 Shape Ladder (`1/2/4/8/16/32/64/128/256`)

- `1`: Link count == 1 (0 symlinks/hardlinks), zero tabs, & max 1 statement/line.
- `2`: Lean 2-file `tests/` suite (`test_functional.oo` + `test_refusal.oo`, 0 source-grepping).
- `4`: Max 4 nesting depth & 4-Axis Code Review (`ooda-verify Gate` + `Semantic & Spec` + `Native Binary & Systems` + `Ecosystem & Registry`).
- `8`: Max 8 params/fn, 8-entry product repo root.
- `16`: Min 16 lines/file (`anchor.oo` exempt), max 16 entries/dir, max 16 fns/file. `32`: 32 explicit capabilities (`0..31`), max 32 chars/name, <=32 `.oo` pages/repo.
- `64`: Max 64 code lines/fn. `128`: Max 128 chars/line. `256`: Max 256 lines/file.

## CLI Laws & Self-Verification Surface

- The retired `bin/openooda` verbs were `check`/`audit`/`status`/`verify`, `cards`, `about`,
  `theme <name>`, `--self-test`, `--help`, `--version`, and additive `--json`.
- Subcommand dispatch only (`<binary> <subcommand>`); `--persona`, `--mode`, `--personas` flags are
  forbidden and every unknown argument or `..` traversal operand refuses with exit `2`.
- Every canonical binary implements `<binary> about`, connects output to `ooda-theme`, supports
  `NO_COLOR` + `--json`, and refuses unknown flags (`--unknown-flag-zzz`) with exit `2`.
- The `openooda` self-check binary and `core/card_check.oo` are retired. This repo is docs only.
  `layers.md` carries the live census: `69` product packages (`16`/`29`/`18`/`6`), `ooda-ocode`,
  no `ooda-code`, two git organizations (`openOODA`, `openOODA-private`).
- `README.md` links all nine cards. `AGENTS.md` opens with the canonical constitutional title.

## Syntax, Mandatory `ooda-standard` Reuse & Workflow

- Relative string imports only (`import "core/engine.oo";` or `import "ooda-standard/fs/os/fs.oo";`, never `::`).
  No parens on `if cond { }` / `while cond { }`. No struct trailing commas. Academy headers on every page.
- **Always import `ooda-standard`** for math (`ooda-standard/core/math/exact/...`, `geometry/...`),
  2D/3D physics & collision (`ooda-standard/core/science/phys/classical/...`, `gnc/...`,
  `relativistic/...`, `ooda-standard/core/app/ui/game_engine/...`), frontier AI-for-science &
  graphs (`ooda-standard/core/app/ai/...`), collections (`ooda-standard/core/collection/...`),
  and crypto/hashing (`ooda-standard/sec/hash/...`, `capability/...`)—never re-implement
  duplicate local helpers!
- Build & Verify: `make build && make test` (or `ooda build && ooda test`), then
  `ooda check && ooda audit` and `ooda-verify cycle .` (`quorum_mask=255`).

## Agent Code Intelligence & Tooling (`ooda-language` + `ooda-bridge`)

Every agent (CLI, MCP, or LSP client) has direct access to `ooda-language` and `ooda-bridge` for
zero-grep structural navigation, `ooda-standard` discovery, Power-of-2 headroom inspection, and
full ecosystem tool execution:

| Action | CLI | MCP Tool (`ooda-bridge`) | LSP Command (`ooda-language`) |
| :--- | :--- | :--- | :--- |
| **Read this canonical `AGENTS.md` orientation** | `ooda card` / `cat ~/.openooda/AGENTS.md` | `get_orientation` | `ooda.about` |
| **Search `ooda-standard` for existing functions/types** | `ooda-language search-std <query>` | `ooda_language_search_std` | `ooda.search_std` |
| **Find symbol definition, import & signature** | `ooda-language def <sym> [dir]` | `ooda_language_def` | `ooda.def` |
| **List all call sites & references before editing** | `ooda-language refs <sym> [dir]` | `ooda_language_refs` | `ooda.refs` |
| **Check Power-of-2 shape headroom (`lines/256`, `fns/16`, `sloc/64`)** | `ooda-language shape <path>` | `ooda_language_shape` | `ooda.shape` |
| **Inspect structural skeleton (Loglines, imports, `pub fn`)** | `ooda-language outline <path>` | `ooda_language_outline` | `ooda.outline` |
| **Type-check `.oo` file with `ooda-compiler`** | `ooda-compiler check <file>` | `ooda_compiler_check` | `ooda.check` |
| **Run 8-Hat verification cycle (`quorum_mask=255`)** | `ooda-verify cycle <repo> --json` | `ooda_verify` | `ooda.verify` |
| **Audit host-OS adapter boundary (zero OS plumbing in apps)** | `ooda-verify portability <repo> --json` | `ooda_verify` | `ooda.verify` |
| **Run local/fleet GPU inference (`ooda-engine`)** | `ooda-engine run <prompt>` | `ooda_engine_run` / `ooda_engine_models` / `ooda_loop_reason` | — |
| **Query Knowledge Carts (`ooda-facts`)** | `ooda-facts route <dir> <q>` | `ooda_facts_query` / `ooda_facts_verify` | — |
| **Apply deterministic source fixer** | `ooda fix <file> --yes` | — | `ooda.fix` |

- **Brainstem Gateway (`ooda-bridge`)**:
  `ooda-bridge serve` (stdio) and `ooda-bridge daemon` (`AF_UNIX`) sit on top of the `ooda-bus`
  Spine and expose the built-in tools (`get_orientation`, `ooda_card`, `ooda_verify`,
  `ooda_package_list`, `ooda_compiler_check`, `ooda_language_{symbols,def,refs,search_std,shape,outline}`,
  `ooda_facts_{verify,query}`, `ooda_loop_{status,reason}`, `ooda_engine_{models,run,route}`,
  `ooda_forge_probe`, `list_agents`, `run_{mcode,vibe,devin,grok}`,
  `bridge_{services,health,connect}`, `container_{ollama,comfyui,invokeai}`), loading
  `~/.openooda/agents/*.oot` drop-ins with `IFC 0..3` taint latch and `ooda-vault` secret redaction.
  Register `ooda-bridge` in any JSON MCP client config via `ooda-bridge connect <config.json>`.
- **Core LSP Commands (`ooda-language`)**: `ooda-language` exposes `.oo` language/toolchain
  commands via `workspace/executeCommand` (`ooda.check`, `ooda.fix`, `ooda.def`, `ooda.refs`,
  `ooda.search_std`, `ooda.shape`, `ooda.outline`, `ooda.verify`, `ooda.about`) plus persistent
  `ooda-language serve --unix <sock_path>` holding the warm `ooda-standard` symbol index and `ast_cache`.
- **Package, OS & Realm Lifecycle (`ooda-package`)**: Always use `ooda-package` to install,
  update, or remove openOODA and its parts (never manual `cp`): `ooda-package install openOODA -y`,
  bare groups `ooda-package install @core` / `ooda-package install @system` / `ooda-package remove @apps`
  (`@core`/`@system`/`@apps`/`@games`/`@workstation`/`@all`), fast SHA-256-diff `ooda-package update`,
  `ooda-package install ooda-os -y` (`ooda-flasher` + `~/.openooda/images/ooda-os-x86_64.iso`), and
  `ooda-package install ooda-realms -y` (`ooda-realms` + `~/.openooda/containers/ooda-buildbox/`).
- **Host-OS Adapter Boundary & Tier-1 Hosted Linux Dogfoodability (`host_os=hosted-linux-tier1`)**: Never let
  Linux-specific plumbing (`/dev/ptmx`, `/etc/*`, `ioctl`/`termios`, `/proc/*`/`/sys/*`, GNU/desktop CLI tools) leak
  into app business logic (`layer=apps` or `host_os=hosted-linux-tier1`). Keep all host-OS adapters isolated in
  `ooda-runtime` and `ooda-standard` (verified uniformly by `ooda-verify cycle` and `ooda-verify portability`) so
  Tier-1 apps that run and dogfood cleanly on hosted Linux today are ~95% ready for native openOODA OS.
- **Local Agent Build & Audit Cap (Mistral Vibe)**: Use **3 concurrent Mistral M5 Flash (`mistral-5-0-flash`) agents** to build/implement across disjoint repos (hard cap: max 3 builders concurrently to protect workstation CPU/RAM) and **1 Mistral M5 Nano (`mistral-5-0-nano`) agent** (read-only) to independently test, audit everything, and provide concrete feedback for improvements.
