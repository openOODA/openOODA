# Legacy `oo*` Binary Deprecation Manifest

All `oo*` commands in `~/.openooda/bin` are deprecated as user-facing
interfaces. Canonical names are `ooda-*`. Internal ABI/protocol names
(`oo_ilist`, `OOVFS001`, `oo_hw_op`) are not user commands and stay.

- 200 binaries matched `^oo` in `~/.openooda/bin` on 2026-12-02.
- Each maps to its `ooda-*` counterpart (e.g. `ooarcade` → `ooda-arcade`).
- Removal: next major release; until then they print a deprecation
  note and remain functional.
- Verification: `ls ~/.openooda/bin | grep -c '^oo'` must reach 0 with
  `ooda --help` still green.
