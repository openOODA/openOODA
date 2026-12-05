#!/usr/bin/env python3
"""Validate and publish one approved correctness finding for openOODA/openOODA.

Maintainer setup (provisioning, not performed by this script): environment
`finding-publication` on the default branch, required reviewers with prevent
self review; environment secret `FINDING_APP_PRIVATE_KEY` and variable
`FINDING_APP_ID` for a GitHub App installed only on openOODA/openOODA with
Issues read/write. Sensitive reproductions are never queued. The payload is
data only: this script never executes the repro, `validate` performs no
writes, and dispatching with `publish=true` attests the report is reviewed
and licensed Apache-2.0. Validation diagnostics never echo raw input.
"""

import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass

from finding_github import REPO, FindingError, GhApi

TRACKS = ("compiler-runtime", "stdlib-property")
MANIFEST_KEYS = ("track", "class", "caps", "toolchain", "agent", "model")
REPRO_CAP = 64 * 1024
TITLE_CAP = 256
ISSUE_CAP = 65536
MARKER = "<!-- openooda-finding:{} -->"
REQUIRED = ("title", "manifest", "repro", "expected", "actual", "steps")
FENCE_LINE = re.compile(r"^ {0,3}`{3,}[ \t]*$")


def _reject(msg):
    raise FindingError(msg)


@dataclass(frozen=True)
class Finding:
    fingerprint: str
    title: str
    body: str
    labels: tuple
    track: str
    marker: str


def _no_dupes(pairs):
    seen = {}
    for key, value in pairs:
        if key in seen:
            _reject("duplicate payload key")
        seen[key] = value
    return seen


def _clean_text(name, value, allow_lines=True):
    if not isinstance(value, str):
        _reject(f"{name}: missing or empty")
    value = value.replace("\r\n", "\n")
    if not value.strip():
        _reject(f"{name}: missing or empty")
    if not value.isascii():
        _reject(f"{name}: non-ASCII text")
    if any(ord(ch) < 32 and ch not in "\n" or ord(ch) == 127 for ch in value):
        _reject(f"{name}: forbidden control character")
    if not allow_lines and "\n" in value:
        _reject(f"{name}: must be a single line")
    if "openooda-finding" in value:
        _reject(f"{name}: reserved marker token")
    return value


def _manifest(raw):
    lines = raw.rstrip("\n").split("\n")
    if len(lines) != len(MANIFEST_KEYS):
        _reject("manifest must be exactly six lines")
    fields = {}
    for line, want in zip(lines, MANIFEST_KEYS):
        key, sep, val = line.partition("=")
        if not sep or key != want:
            _reject("malformed manifest line")
        fields[key] = val.strip()
    for key in MANIFEST_KEYS:
        if key != "caps" and not fields[key]:
            _reject(f"manifest {key}= is empty")
    if fields["track"] not in TRACKS:
        _reject("unsupported track")
    if fields["caps"]:
        _reject("manifest caps= must be empty for correctness findings")
    return fields


def _normalize_repro(raw):
    text = raw.replace("\r\n", "\n").rstrip("\n") + "\n"
    if len(text.encode("utf-8")) > REPRO_CAP:
        _reject("repro exceeds the 64 KiB source cap")
    for line in text.split("\n"):
        if FENCE_LINE.match(line):
            _reject("repro contains a possible closing fence")
    return text


def _section(title, value):
    runs = [len(run) for run in re.findall(r"`+", value)]
    fence = "`" * max(3, 1 + (max(runs) if runs else 0))
    return f"## {title}\n\n{fence}\n{value.strip()}\n{fence}\n"


def _body(manifest_raw, repro, expected, actual, steps, marker):
    parts = [
        f"```text\n{manifest_raw}\n```\n",
        f"```oo\n{repro}```\n",
        _section("Expected", expected),
        _section("Actual", actual),
        _section("Reproduction steps", steps),
        marker + "\n",
        "License: Apache-2.0 (maintainer-attested).\n",
    ]
    body = "\n".join(parts)
    if len(body) > ISSUE_CAP:
        _reject("rendered body exceeds GitHub's issue size limit")
    return body


def validate_payload(raw):
    """Parse one dispatch payload into an immutable Finding."""
    try:
        data = json.loads(raw, object_pairs_hook=_no_dupes)
    except json.JSONDecodeError:
        _reject("payload is not valid JSON")
    if not isinstance(data, dict):
        _reject("payload must be a JSON object")
    for key in data:
        if key not in set(REQUIRED) | {"opt_out"}:
            _reject("unknown payload key")
    for key in REQUIRED:
        if key not in data:
            _reject(f"missing payload key: {key}")
    opt_out = data.get("opt_out", False)
    if not isinstance(opt_out, bool):
        _reject("opt_out must be a boolean")
    title = _clean_text("title", data["title"], allow_lines=False).strip()
    if not title.lower().startswith("[finding]"):
        title = "[finding] " + title
    if len(title) > TITLE_CAP:
        _reject("title too long")
    fields = _manifest(_clean_text("manifest", data["manifest"]))
    manifest = "\n".join(f"{key}={fields[key]}" for key in MANIFEST_KEYS)
    repro = _normalize_repro(_clean_text("repro", data["repro"]))
    expected = _clean_text("expected", data["expected"])
    actual = _clean_text("actual", data["actual"])
    steps = _clean_text("steps", data["steps"])
    raw_fp = (fields["track"] + "\x00" + repro).encode("utf-8")
    digest = hashlib.sha256(raw_fp).hexdigest()
    marker = MARKER.format(digest)
    body = _body(manifest, repro, expected, actual, steps, marker)
    labels = ["finding"] + (["opt-out"] if opt_out else [])
    return Finding(fingerprint=digest, title=title, body=body,
                   labels=tuple(labels), track=fields["track"], marker=marker)


def publish(finding, github):
    """Create the finding issue once; return the issue URL."""
    url = github.find_existing(finding.marker)
    if url:
        return url
    return github.create_issue(finding.title, finding.body,
                               list(finding.labels))


def main(argv):
    if len(argv) != 2 or argv[1] not in ("validate", "publish"):
        print("usage: publish_finding.py validate|publish", file=sys.stderr)
        return 2
    raw = os.environ.get("FINDING_PAYLOAD", "")
    if not raw:
        print("ERR finding: FINDING_PAYLOAD is empty", file=sys.stderr)
        return 2
    try:
        finding = validate_payload(raw)
    except FindingError as err:
        print(f"ERR finding: {err}", file=sys.stderr)
        return 1
    if argv[1] == "validate":
        print(f"fingerprint={finding.fingerprint}")
        print(f"track={finding.track}")
        print(f"labels={','.join(finding.labels)}")
        return 0
    token = os.environ.get("FINDING_TOKEN", "")
    if not token:
        print("ERR finding: FINDING_TOKEN is empty", file=sys.stderr)
        return 2
    if os.environ.get("FINDING_FINGERPRINT", "") != finding.fingerprint:
        print("ERR finding: payload fingerprint does not match validate job",
              file=sys.stderr)
        return 1
    try:
        github = GhApi(token, os.environ.get("FINDING_APP_SLUG", ""))
        url = publish(finding, github)
    except FindingError as err:
        print(f"ERR finding: {err}; not retrying, "
              f"check {REPO} before rerunning", file=sys.stderr)
        return 1
    print(f"issue={url}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
