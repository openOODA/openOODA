# layers.md — The 5-Organization Architecture Map (`ooda layers`)

1. **Umbrella (`@openOODA` — `4` Repos + `.github` Org Profile)**: Constitutional governance & Quick Cards (`cards/`), `openOODA`, `catalog`, `install`, `website`.
2. **`@openOODA-core` (Toolchain, Runtime, AI, Engine & Signing — `16` Packages)**:
   - Toolchain & Brainstem (`8`): `ooda`, `ooda-compiler`, `ooda-runtime` (`libooda-runtime*.a`), `ooda-standard`, `ooda-package`, `ooda-language` (LSP), `ooda-bridge` (**Brainstem / Blood-Brain Barrier**: MCP, AI, containers `ollama:11434`/`comfyui:8188`/`invokeai:9091`, mesh/SSH, `IFC 0..3`), `ooda-verify` (8-hat verifier).
   - Foundations, Simulation & AI (`8`): `ooda-cartridge`, `ooda-database`, `ooda-engine`, `ooda-forge`, `ooda-loop`, `ooda-sign`, `ooda-simulation`, `ooda-version`.
3. **`@openOODA-system` (Kernel, Boot, Drivers, Spine, Daemons, OS, Shell & Desktop — `29` Packages)**:
   - Kernel & Hardware (`7`): `ooda-archive`, `ooda-boot`, `ooda-drivers`, `ooda-firmware`, `ooda-hardware`, `ooda-kernel`, `ooda-realms` (replaces `ooda-container`).
   - Daemons & Spine (`7`): `ooda-authority`, `ooda-bus` (**OS-internal Spine**: display/audio/power/thermal/hardware IPC), `ooda-connect`, `ooda-filesystem`, `ooda-firewall`, `ooda-health`, `ooda-tools`.
   - Network, Shell, OS & Desktop (`15`): `ooda-compositor`, `ooda-dashboard`, `ooda-greeter`, `ooda-linux`, `ooda-network`, `ooda-os`, `ooda-panel`, `ooda-portal`, `ooda-screensaver`, `ooda-settings`, `ooda-shell`, `ooda-start`, `ooda-theme`, `ooda-vault`, `ooda-web`.
4. **`@openOODA-apps` (Flagship Native Applications — `18` Packages)**:
   - `ooda-calculator`, `ooda-calendar`, `ooda-camera`, `ooda-chat`, `ooda-clock`, `ooda-files`, `ooda-flasher`, `ooda-flathub`, `ooda-frame`, `ooda-notepad`, `ooda-ocode`, `ooda-passwords`, `ooda-photos`, `ooda-remote`, `ooda-screenshot`, `ooda-software`, `ooda-studio`, `ooda-terminal`.
5. **`@openOODA-games` (Native Games — `6` Active Packages)**:
   - `ooda-capella`, `ooda-corsair`, `ooda-island`, `ooda-parcel`, `ooda-ski`, `ooda-voxel` (`ooda-simulation` lives in `@openOODA-core`).
6. **Boundary & `400xx` Port Law** ([`cards/ports.md`](ports.md)): `ooda-bus` (**Spine**) is local-only IPC (VMO rings / `AF_UNIX`, never TCP); `ooda-bridge` (**Brainstem**, `~/.openooda/run/bridge.sock`) and `ooda-language` (`~/.openooda/run/ooda-language.sock`) default to local `AF_UNIX`; network services allocate by OODA phase — `4001x` Observe (`40010` dashboard, `40011` health, `40012` cartridge, `40014` database), `4002x` Orient (`40020` bridge, `40021` connect daemon, `40022` mesh, `40023` relay, `40024` dns, `40025` language), `4003x` Decide (`40030..40031` engine, `40032` forge, `40033` loop), `4004x` Act (`127.0.0.1` only: `40040` portal, `40041` realms, `40042` settings, `40043` ocode, `40044` frame), plus external containers (`11434` Ollama, `9091` InvokeAI avoiding Cockpit `:9090`, `8188` ComfyUI).
7. **Fleet Census**: `69` active product packages (`16` core + `29` system + `18` apps + `6` games) + `4` `@openOODA` umbrella repos = `73` product+platform repos; plus `5` `.github` org-profile repos = `78` total repos across the 5 canonical organizations.
