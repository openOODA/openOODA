# <img src="https://raw.githubusercontent.com/openOODA/.github/master/brand/option-b/openOODA.svg" width="36" align="top"> openOODA

Capability-secured computing stack built 100% in native `.oo` with zero ambient authority and single-cycle 64-bit hardware/software capabilities (`CapReg64`) — `68` product packages across `5` canonical organizations (`79` repos total).

- **Website**: [https://openooda.org](https://openooda.org)
- **Security Challenge**: [openooda.org/challenge](https://openooda.org/challenge) ([`openOODA/challenge`](https://github.com/openOODA/challenge) · [`openOODA/fixer`](https://github.com/openOODA/fixer))
- **Binary & ISO Release Hub**: [`openOODA/install@hub`](https://github.com/openOODA/install/releases/tag/hub)
- **Package Registry**: [`openOODA/catalog`](https://github.com/openOODA/catalog)
- **Brand & Icon Gallery**: [`openOODA/.github/brand`](https://github.com/openOODA/.github/tree/master/brand)

## Quick Install

```sh
curl -fsSL https://openooda.org/install.sh | bash
```

Manage organizations and packages with `ooda-package`:

```sh
ooda-package group list            # List @core, @system, @apps, @games, @workstation, @all
ooda-package install @core         # 11 @openOODA-core toolchain, interface, signing & version packages
ooda-package install @system       # 29 capability-sandboxed @openOODA-system kernel, daemons & shell
ooda-package install @apps         # 19 flagship @openOODA-apps applications
ooda-package install @games        # 9 @openOODA-games engine & native games titles
ooda-package install @workstation  # Full workstation stack (@core + @system + @apps + @games)
ooda-package install @all          # Complete 5-organization stack (68 packages)
```

## 5-Organization Architecture

| Icon | Organization | Repos | Scope |
| :---: | :--- | :---: | :--- |
| <img src="https://raw.githubusercontent.com/openOODA/.github/master/brand/option-b/openOODA.svg" width="28"> | [`@openOODA`](https://github.com/openOODA) | `6` + `.github` | Governance & Quick Cards (`openOODA`), Binary & ISO Hub (`install`), Package Catalog (`catalog`), Website (`website`), Security Challenge (`challenge`, `fixer`) |
| <img src="https://raw.githubusercontent.com/openOODA/.github/master/brand/option-b/openOODA-core.svg" width="28"> | [`@openOODA-core`](https://github.com/openOODA-core) | `11` + `.github` | Master CLI (`ooda` incl. build/format/binary), Compiler (`ooda-compiler` incl. `--target x86_64-openooda`), Runtime (`ooda-runtime` / `libooda-runtime*.a` via `OODA_RUNTIME_ROOT`), Standard Library (`ooda-standard`), `ooda-package`, `ooda-language`, `ooda-bridge`, `ooda-verify`, `ooda-interface`, Signing & Provenance (`ooda-sign`), `ooda-version` |
| <img src="https://raw.githubusercontent.com/openOODA/.github/master/brand/option-b/openOODA-system.svg" width="28"> | [`@openOODA-system`](https://github.com/openOODA-system) | `29` + `.github` | Kernel & Boot (`ooda-kernel`, `ooda-boot`, `ooda-drivers`), Zero-Root Daemons (`ooda-start`, `ooda-bus`, `ooda-authority`, `ooda-container`, `ooda-filesystem`, `ooda-health`, `ooda-inference`), Security (`ooda-firewall`, `ooda-vault`, `ooda-connect`), Hardware/Data/Shell/Desktop (`ooda-hardware`, `ooda-data`, `ooda-shell`, `ooda-theme`, `ooda-compositor`, `ooda-dashboard`, `ooda-panel`, `ooda-portal`, `ooda-screensaver`, `ooda-settings`, `ooda-web`) |
| <img src="https://raw.githubusercontent.com/openOODA/.github/master/brand/option-b/openOODA-apps.svg" width="28"> | [`@openOODA-apps`](https://github.com/openOODA-apps) | `19` + `.github` | Flagship Native Applications (`ooda-browser`, `ooda-calculator`, `ooda-calendar`, `ooda-camera`, `ooda-chat`, `ooda-clock`, `ooda-code`, `ooda-files`, `ooda-flasher`, `ooda-media`, `ooda-notepad`, `ooda-office`, `ooda-passwords`, `ooda-photos`, `ooda-remote`, `ooda-screenshot`, `ooda-software`, `ooda-studio`, `ooda-terminal`) |
| <img src="https://raw.githubusercontent.com/openOODA/.github/master/brand/option-b/openOODA-games.svg" width="28"> | [`@openOODA-games`](https://github.com/openOODA-games) | `9` + `.github` | Deterministic Game Engine & Native Games (`ooda-engine`, `ooda-arcade`, `ooda-capella`, `ooda-commander`, `ooda-island`, `ooda-retro`, `ooda-ski`, `ooda-strike`, `ooda-voxel`) |

`ooda-standard` organizes math, proofs, science, collections, and cryptography modules under [`ooda-standard`](https://github.com/openOODA-core/ooda-standard). See [`ROADMAP.md`](ROADMAP.md) and [`spec/01-lexical.md`](spec/01-lexical.md) for the active clean-break engineering specification and validation status.

## Implementation Status & Active Roadmap

| Capability Area | Live Today | Active Target ([`ROADMAP.md`](ROADMAP.md)) |
| :--- | :--- | :--- |
| **Compiler (`ooda-compiler`)** | Self-hosted `S1 == S2` fixed-point (`v0.41.0`) with pure-`.oo` native `PATH=""` ELF64/PE32+ backends and LLVM IR (`ELF64`, `PE32+`, `nostd`, `openooda`, `uefi`, `wasm32`), `[T; N]`, ADTs, generics/traits/closures, `@repr(C)`, `MmioPtr[T]`, `asm!`, Typed AST → MIR, `&*Cap`/OODA/SMT, Cat-5 PQC builtins | Native AArch64/RISC-V/WASM/GPU backends + full Phase 5–8 optimization |
| **Runtime (`ooda-runtime`)** | Pure-`.oo` zero-C zero-stub static runtime (`v6.4.1`, `15` archives, `0` MD5/SHA-1), Cat-5 PQC (`ML-KEM-1024`, `ML-DSA-87`, `SLH-DSA-SHAKE-256f/s`), constant-time compare & universal byte wipe, 16B Safe-Linking slabs + TLS caches, 1-bit literal ARC, `clone3`/`futex` SMP threads, `AuditRing` traps, Landlock | Phase 6 bare-metal SMP/ABI alignment & formal proofs |
| **Stdlib (`ooda-standard`)** | Capability-explicit pure-`.oo` stdlib with deduplicated generic collections (`Vec`, `HashMap`, `BTreeMap`), `core/io` (`bytes`, `buf_io`, `fmt`), async `epoll`/`sysio`, WAL/binwire, AEAD/PQC (`SHA-2/3`, `BLAKE3`, `ML-KEM`, `ML-DSA`), COSMIC HiDPI UI & local feedback standard | Phase 5.4+ CNSA 2.0 Cat-5 migration, multi-limb `U256`/`U384` ZK/STARKs, and full scientific/AI validation |
| **OS & System (`@openOODA-system`)** | Bare-metal `ooda-boot` + `ooda-kernel` (paging/SMEP/SMAP/KASLR/GOP/ATA) + VirtIO drivers + live Wayland/DRM `ooda-compositor` & `ooda-panel` + hosted Linux CLI suites | Phase 6–8 `@repr(C)`/`MmioPtr[T]` kernel/drivers, Ring-3 syscall ABI + SMP, Linux-decoupled daemons, `make qemu-smoke` native OS boot & Cortex AI stack |

## The 8 Quick Cards (`cards/`) & Spec (`spec/`)

| Card | CLI Command | Description |
| :--- | :--- | :--- |
| [`cards/ooda.md`](cards/ooda.md) | `ooda` | Ecosystem overview, install commands, and workflow reference |
| [`cards/layers.md`](cards/layers.md) | `ooda layers` | Complete 5-organization and 79-repository map |
| [`cards/spec.md`](cards/spec.md) | `ooda spec` | `.oo` syntax, types, structs, `match`, and `ooda-standard` builtins |
| [`cards/rules.md`](cards/rules.md) | `ooda rules` | Power-of-2 shape ladder (`1 / 2 / 4 / 8 / 16 / 32 / 64 / 128 / 256`) and engineering rules |
| [`cards/ui.md`](cards/ui.md) | `ooda ui` | `ooda-theme` 26 presets, 43 semantic color tokens, TUI/Wayland layout laws |
| [`cards/security.md`](cards/security.md) | `ooda security` | `CapReg64` (`32 + 32 = 64`), `ooda-container` containment, and PQC/provenance (`ooda-sign`) |
| [`cards/privacy.md`](cards/privacy.md) | `ooda privacy` | Zero telemetry, `ooda-portal` hardware lease gates, and `ooda-vault` PII scrubbing |
| [`cards/defense.md`](cards/defense.md) | `ooda defense` | Active defense (`ooda-firewall`), IOMMU DMA guards, and DRAM zeroization |

## License, Security & Public Hub

- **License:** [`Apache-2.0 WITH LLVM-exception`](LICENSE) — permissive commercial & open-source adoption with patent grant and zero runtime attribution friction on compiled binaries. See [`TRADEMARKS.md`](TRADEMARKS.md) for brand guidelines.
- **Security & Threat Model:** [`SECURITY.md`](SECURITY.md) & [`THREAT_MODEL.md`](THREAT_MODEL.md).
- **Public Issues, Discussions & Advisories:** All `openOODA-*` component repositories remain **private**. Direct all public comments, bug reports, design discussions, and private vulnerability reports exclusively to [`openOODA/openOODA`](https://github.com/openOODA/openOODA):
  - **Issues:** [github.com/openOODA/openOODA/issues](https://github.com/openOODA/openOODA/issues)
  - **Discussions:** [github.com/openOODA/openOODA/discussions](https://github.com/openOODA/openOODA/discussions)
  - **Private Security Advisories:** [github.com/openOODA/openOODA/security/advisories/new](https://github.com/openOODA/openOODA/security/advisories/new)
