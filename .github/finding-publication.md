# Finding publication (maintainer runbook)

Correctness findings arrive as maintainer-reviewed drafts and are published as
issues on `openOODA/openOODA` by `publish-finding.yml` under a bot identity.
Sensitive reproductions are never queued through this path.

## Provisioning (one time)

- GitHub App installed **only** on `openOODA/openOODA` with **Issues:
  read/write**. Note its App ID and generate a private key.
- Environment `finding-publication`, deployment branch restricted to the
  default branch (`master`), **required reviewers** configured, and **prevent
  self review** enabled.
- In that environment: secret `FINDING_APP_PRIVATE_KEY`; environment variable
  `FINDING_APP_ID`.

## Payload contract

`workflow_dispatch` inputs:

- `payload` (required string): a single JSON object with exactly the keys
  `title`, `manifest`, `repro`, `expected`, `actual`, `steps` (strings) and
  optional `opt_out` (boolean). No reporter field — this first version carries
  no public third-party attribution.
- `publish` (optional boolean, default `false`): explicit maintainer
  attestation that the report is reviewed, shareable, and licensed
  **Apache-2.0**. Only `publish=true` reaches the issue-create step.

GitHub's dispatch input budget is 65,535 characters total; the validator
independently caps the repro source at 64 KiB.

`manifest` is exactly six `key=value` lines, one per line, in this order:
`track`, `class`, `caps`, `toolchain`, `agent`, `model`. `track` is
`compiler-runtime` or `stdlib-property`; `class` is descriptive;
`caps` is empty; `agent`/`model` identify the discovery session
(`model=unknown` when unavailable).

## Flow

1. `validate` (default-branch only, `contents: read`) parses the payload with
   no writes and logs only a sanitized summary (fingerprint, track, labels).
2. `publish` (needs `validate`, `publish=true`, `master`, environment
   `finding-publication`, concurrency group `finding-<fingerprint>`) mints the
   App token and calls `publish_finding.py publish`.
3. The script re-validates, checks the fingerprint from the validate job,
   searches for an existing issue carrying the deterministic marker
   `<!-- openooda-finding:HEX -->`, and creates one `finding`-labeled issue
   only when absent. A failed lookup stops the run rather than risking a
   duplicate; a failed create is reported without blind retry.

The workflow never compiles or executes the repro, never posts comments or
verdicts, and does not touch any other repository.

## Dry run (validate only)

    jq -Rs '{payload: ., publish: false}' finding.json | gh workflow run publish-finding.yml --repo openOODA/openOODA --ref master --json

Switching `publish` to `true` starts the approval-gated publish job. The
payload is workflow data, not a secret — the run logs only the sanitized
summary, but treat drafts as reviewed public text.
