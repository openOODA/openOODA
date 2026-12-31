# ooda.md — How to Quickly Build & Adapt openOODA Software (`ooda ooda`)

1. **Find Where Code Belongs (Never Duplicate Repos)**:
   - Run `ooda about` (lists the 5 canonical organizations) or `ooda search <keyword>` before writing code.
   - Route UI/viewport work to `ooda-frame` (package group `@apps`, `.oot` definitions + `audit-ui`), simulation/game work to `openOODA-private/ooda-simulation` (4 pipelines + `ooda-network` netlock), and original games to package group `@games` (`ooda-capella`, `ooda-island`, `ooda-parcel`, `ooda-ski`, `ooda-voxel`). Coding-agent work goes to `openOODA-private/ooda-ocode`.
   - Add new features as clean subcommands inside the canonical domain binary (`<binary> <subcommand>`), never via `--mode`/`--persona` flags or symlinks.

2. **Standard Repository Anatomy (`<= 32` `.oo` Pages, `<= 8` Entries/Dir)**:
   - `main.oo`: Capability-explicit entrypoint (`pub fn main(fs_r: &FsReadCap, ...) -> Result[Int, String]`), routing `--help`, `--version`, `about`, `--mcp`, and subcommands; unknown flags MUST exit `2`.
   - `core/`: Pure deterministic domain logic (`<= 256` lines/file, `<= 64` code lines/fn, `<= 8` fns/file).
   - `render/`: Output formatting wired to **`ooda-theme`** semantic tokens (`ui_accent`, `status_success`, `status_error`, `diff_added`, etc.) with `NO_COLOR` & `--json` support.
   - `ipc/`: Optional `--mcp` JSON-RPC tool server (`json_unescape`-safe).
   - `tests/`: At least 1 real functional I/O test + 1 negative-trust refusal test (`--unknown-flag-zzz` -> exit `2`, invalid capability -> `Err`).

3. **3-Command Fast OODA Loop**:
   - `ooda build && ooda test` -> Compile (`main.oo -> dist/<bin>`) and run functional + negative-trust tests.
   - `ooda check && ooda audit` -> Verify `1/2/4/8/16/32/64/128/256` shape ladder and 8-hat `ooda-verify cycle` (`quorum_mask=255`).
   - `ooda sync` -> Pull latest GitHub commits across `$OODA_POLYROOT/openOODA*` and rebuild changed binaries into `~/.openooda/bin/`.
