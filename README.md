# `openOODA` · [Library]

Public specification, governance, quick cards, threat model, and community issue hub for the openOODA stack.

## Scope & Boundary
- **OWNS**: Language specs (`spec/`), 9 Quick Cards (`cards/`), security/threat docs, and public issue tracking.
- **DELEGATES**: `ooda` CLI (renders `cards/*.md`) and `openOODA-*` component repositories (host source implementations).
- **BOUNDARY**: `spec` (documentation and governance repository; no compiled binary artifact).

## Quickstart
- **Cards**: [`ooda`](cards/ooda.md) · [`layers`](cards/layers.md) · [`spec`](cards/spec.md) · [`rules`](cards/rules.md)
- [`ui`](cards/ui.md) · [`security`](cards/security.md) · [`privacy`](cards/privacy.md) · [`defense`](cards/defense.md) · [`ports`](cards/ports.md)
- **Specs**: [`01-lexical.md`](spec/01-lexical.md) · [`ROADMAP.md`](ROADMAP.md) · [`SECURITY.md`](SECURITY.md)

## Verify, Targets & Security
```sh
make verify && make test
```
- **Targets**: `none` (specification and governance repository)
- **Capabilities (`CapReg64`)**: `none` · **Purity**: `docs` (zero `.py`/`.js` payloads outside `.github/scripts/`)
- **Docs**: [`AGENTS.md`](AGENTS.md) · [`TRADEMARKS.md`](TRADEMARKS.md)
- **Links**: [openooda.org](https://openooda.org) · [Issues](https://github.com/openOODA/openOODA/issues) · [LICENSE](LICENSE)
