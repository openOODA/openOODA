# layers.md — The 5-Organization Architecture Map (`ooda layers`)

1. **Umbrella (`@openOODA` — `4` Repos + `.github` Org Profile)**: Constitutional governance & Quick Cards (`cards/`), `openOODA`, `catalog`, `install`, `website`.
2. **`@openOODA-core` (Toolchain, Runtime, AI, Engine & Signing — `17` Packages)**:
   - Toolchain & Brainstem (`8`): `ooda`, `ooda-compiler`, `ooda-runtime` (`libooda-runtime*.a`), `ooda-standard`, `ooda-package`, `ooda-language` (LSP), `ooda-bridge` (**Brainstem / Blood-Brain Barrier**: MCP, AI, containers `ollama:11434`/`comfyui:8188`/`invokeai:9090,9091`, mesh/SSH, `IFC 0..3`), `ooda-verify` (8-hat verifier).
   - Foundations, Engine & AI (`9`): `ooda-database`, `ooda-engine`, `ooda-inference`, `ooda-interface`, `ooda-knowledge`, `ooda-ore`, `ooda-sign`, `ooda-torch`, `ooda-version`.
3. **`@openOODA-system` (Kernel, Boot, Drivers, Spine, Daemons, Shell & Desktop — `27` Packages)**:
   - Kernel & Hardware (`7`): `ooda-archive`, `ooda-boot`, `ooda-drivers`, `ooda-firmware`, `ooda-hardware`, `ooda-kernel`, `ooda-realms` (replaces `ooda-container`).
   - Daemons & Spine (`7`): `ooda-authority`, `ooda-bus` (**OS-internal Spine**: display/audio/power/thermal/hardware IPC), `ooda-connect`, `ooda-filesystem`, `ooda-firewall`, `ooda-health`, `ooda-tools`.
   - Network, Shell & Desktop (`13`): `ooda-compositor`, `ooda-dashboard`, `ooda-network`, `ooda-os`, `ooda-panel`, `ooda-portal`, `ooda-screensaver`, `ooda-settings`, `ooda-shell`, `ooda-start`, `ooda-theme`, `ooda-vault`, `ooda-web`.
4. **`@openOODA-apps` (Flagship Native Applications — `15` Packages)**:
   - `ooda-calendar`, `ooda-clock`, `ooda-files`, `ooda-flasher`, `ooda-flathub`, `ooda-frame`, `ooda-notepad`, `ooda-ocode`, `ooda-passwords`, `ooda-photos`, `ooda-remote`, `ooda-screenshot`, `ooda-software`, `ooda-studio`, `ooda-terminal`.
5. **`@openOODA-games` (Native Games — `1` Active Package)**:
   - `ooda-corsair` (`ooda-engine` lives in `@openOODA-core`).
6. **Boundary Law**: `ooda-bus` (**Spine**) stays strictly inside one openOODA machine; `ooda-bridge` (**Brainstem**) sits atop it (and standalone on Linux) translating all external/AI/container/network protocols under `IFC 0..3` and `ooda-vault` redaction.
7. **Fleet Census**: `60` active product packages (`17` core + `27` system + `15` apps + `1` games) + `4` `@openOODA` umbrella repos = `64` product+platform repos; plus `5` `.github` org-profile repos = `69` total repos across the 5 canonical organizations.
