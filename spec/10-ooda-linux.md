# 10 — `openOODA Linux` (`ID=ooda-linux`)

Status: Active Specification (Wave 0–2 Core Fixes Landed, Wave 3 Orchestrator Initialized)
Repo: `openOODA-system/ooda-linux`

## 1. Identity & Goals
- **OS Identity**: `openOODA Linux` (`ID=ooda-linux`, `VARIANT="OODA DE"`).
- **Immutable Atomic LFS-from-Source**: Pure-`.oo` build orchestration producing a KSPP-hardened mainline Linux `7.x` kernel, all-in `systemd`, `dbus-broker`, `iwd`, `bluez`, `PipeWire` + `WirePlumber`, and an immutable `/usr` EROFS (`-zzstd,9 -C 65536 -Ededupe`) + `dm-verity` image.
- **Desktop & Apps**: Pure-`.oo` `ooda-compositor`, `ooda-gateway-wayland`, `ooda-de-shell`, `ooda-greeter`, `ooda-portal`, `ooda-ocode`, all **71/71** openOODA catalog packages pre-seeded in `/var/lib/openooda`, and offline **Bazaar (`io.github.kolunmi.Bazaar`)** via Flathub. Zero GNOME, zero other Linux desktop apps.
- **Optional Extensions (`systemd-sysext`)**:
  - `ooda-dev.sysext` (~45 MiB zstd): `clang`, `lld`, LLVM binutils, `compiler-rt`, `git`, `make` (dynamically linked against Stage 1 `libLLVM.so`).
  - `ooda-tailscale.sysext` (~9–14 MiB zstd): `tailscale` + `tailscaled` (`CGO_ENABLED=0`, `TS_DEBUG_FIREWALL_MODE=nftables`).

## 2. 11-Partition A/B/C SafeMode GPT Layout
| # | Partition | Format / Flags | Purpose |
|---|---|---|---|
| 1 | `ESP` (`/efi`) | FAT32, 2 GiB | `systemd-boot` + signed UKIs (`ooda-<ver>+3-0.efi`, `ooda-safemode.efi`) |
| 2–4 | `usr_A`, `verity_A`, `verity_sig_A` | EROFS + `dm-verity` + sig | Active Slot A (`ooda_usr_<ver>`) |
| 5–7 | `usr_B`, `verity_B`, `verity_sig_B` | `_empty` initially | OTA Slot B (`systemd-sysupdate` alternates A <-> B) |
| 8–10 | `usr_C`, `verity_C`, `verity_sig_C` | `ReadOnly` + `NoAuto` (bit 63) | Factory-fresh SafeMode (`ooda_safemode_*`, never touched by OTA) |
| 11 | `root` | LUKS2 (TPM2 PCR 7 + signed PCR 11) + Btrfs `zstd:1` | `@`, `@var`, `@openooda`, `@home` (`systemd-homed`), `@flatpak`, `@snapshots` |

## 3. Trust & Rollback
- Custom self-signed openOODA `PK`/`KEK`/`db` Secure Boot keys + PCR-11 signing key (kept strictly outside git in `/home/jeryd/registry-signing-key/secureboot/`).
- `boot-complete.target.d/10-ooda-healthy.conf` requires `ooda-desktop-healthy.target` + `RuntimeWatchdogSec=30s` + 180s assessment timeout -> `systemd-bless-boot.service`.
- 3 failed boots automatically roll back to the previous slot; Slot C SafeMode (`ooda-safemode.efi`, `ooda.safemode=1`, distinct `IMAGE_ID=openooda-safemode` and `PARTUUID`s) is always available for recovery.
- `ooda-package` executes real read-only Btrfs snapshots on `/var/lib/openooda` before mutations.

## 4. Ship-of-Theseus Ladder (`S01..S18` -> 100% `openOODA OS`)
Tracked in `openOODA-system/ooda-linux/spec/theseus.oot`.
