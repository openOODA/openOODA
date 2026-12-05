#!/usr/bin/env python3
"""GitHub API seam for publish_finding — `gh api` only, never a shell.

Duplicates are recognized only when the deterministic marker sits on its own
line in an issue authored by the publishing bot identity itself; anything else
stops the run rather than risking a second issue. Lookup responses are parsed
with `--paginate --slurp` and must be a nonempty list of list-of-dict pages;
anything malformed fails closed.
"""

import json
import os
import re
import subprocess

REPO = "openOODA/openOODA"
ISSUE_URL = re.compile(
    r"^https://github\.com/openooda/openooda/issues/\d+$", re.I)
SLUG = re.compile(r"^[a-z0-9-]+$")


class FindingError(ValueError):
    """An API outcome that refuses publication."""


def _reject(msg):
    raise FindingError(msg)


def _pages(raw):
    """Slurped pages: nonempty list of pages, each a list of dicts."""
    try:
        pages = json.loads(raw)
    except json.JSONDecodeError:
        _reject("issue lookup returned invalid pages")
    if not isinstance(pages, list) or not pages:
        _reject("issue lookup returned invalid pages")
    for page in pages:
        if not isinstance(page, list):
            _reject("issue lookup returned invalid pages")
        for record in page:
            if not isinstance(record, dict):
                _reject("issue lookup returned invalid pages")
    return pages


class GhApi:
    def __init__(self, token, app_slug):
        if not SLUG.fullmatch(app_slug or ""):
            _reject("FINDING_APP_SLUG is missing or invalid")
        self._bot_login = f"{app_slug}[bot]"
        self._env = dict(os.environ)
        self._env["GH_TOKEN"] = token

    def _gh(self, args, stdin=None):
        out = subprocess.run(["gh", "api", *args], env=self._env,
                             input=stdin, capture_output=True, text=True)
        if out.returncode != 0:
            _reject("gh api call failed")
        return out.stdout

    def _own_marker_hit(self, issue, marker):
        user = issue.get("user") or {}
        if str(user.get("type", "")) != "Bot":
            return ""
        if str(user.get("login", "")) != self._bot_login:
            return ""
        body = issue.get("body") or ""
        for line in body.split("\n"):
            if line == marker:
                url = issue.get("html_url", "")
                if not isinstance(url, str) or not ISSUE_URL.fullmatch(url):
                    _reject("matching issue has a missing or invalid URL")
                return url
        return ""

    def find_existing(self, marker):
        raw = self._gh(["--paginate", "--slurp",
                        f"repos/{REPO}/issues?state=all&labels=finding"
                        "&per_page=100"])
        for page in _pages(raw):
            for issue in page:
                if "pull_request" in issue:
                    continue
                url = self._own_marker_hit(issue, marker)
                if url:
                    return url
        return ""

    def create_issue(self, title, body, labels):
        payload = json.dumps(
            {"title": title, "body": body, "labels": labels},
            separators=(",", ":"))
        out = self._gh([f"repos/{REPO}/issues", "-X", "POST", "--input", "-"],
                       stdin=payload)
        try:
            result = json.loads(out)
        except json.JSONDecodeError:
            _reject("create_issue returned invalid JSON")
        if not isinstance(result, dict):
            _reject("create_issue returned an invalid response")
        url = result.get("html_url", "")
        if not isinstance(url, str) or not ISSUE_URL.fullmatch(url):
            _reject("create_issue returned a missing or invalid URL")
        return url
