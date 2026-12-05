#!/usr/bin/env python3
"""Unit tests for finding_github — mocked gh api, synthetic records only."""

import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finding_github as fg
import publish_finding as pf

ISSUE_URL = "https://github.com/openOODA/openOODA/issues/99"
SLUG = "openooda-finding-app"


def gh_result(rc=0, stdout="", stderr=""):
    proc = mock.Mock()
    proc.returncode = rc
    proc.stdout = stdout
    proc.stderr = stderr
    return proc


def slurp(*pages):
    return gh_result(stdout=json.dumps(list(pages)))


def bot_issue(marker, url=ISSUE_URL, login=None, utype="Bot", body=None):
    return {"body": body if body is not None else f"text\n{marker}\nmore",
            "html_url": url,
            "user": {"login": login or SLUG + "[bot]", "type": utype}}


class PagesShape(unittest.TestCase):
    def test_empty_raw_refuses(self):
        with self.assertRaises(fg.FindingError):
            fg._pages("")

    def test_empty_list_refuses(self):
        with self.assertRaises(fg.FindingError):
            fg._pages("[]")

    def test_empty_page_ok(self):
        self.assertEqual(fg._pages("[[]]"), [[]])

    def test_object_refuses(self):
        with self.assertRaises(fg.FindingError):
            fg._pages("{}")

    def test_nonlist_page_refuses(self):
        with self.assertRaises(fg.FindingError):
            fg._pages('[{"a":1}]')

    def test_nondict_record_refuses(self):
        with self.assertRaises(fg.FindingError):
            fg._pages('[["x"]]')

    def test_valid_pages(self):
        self.assertEqual(fg._pages('[[{"a":1}],[{"b":2}]]'),
                         [[{"a": 1}], [{"b": 2}]])


class GhApiCalls(unittest.TestCase):
    def api(self):
        return fg.GhApi("tok", SLUG)

    def find(self, stdout, marker="m"):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(stdout=stdout)) as run:
            result = self.api().find_existing(marker)
        return result, run

    def test_endpoint_and_bot_marker(self):
        marker = pf.MARKER.format("ab" * 32)
        url, run = self.find(json.dumps([[bot_issue(marker)]]), marker)
        self.assertEqual(url, ISSUE_URL)
        args = run.call_args[0][0]
        self.assertEqual(args[:2], ["gh", "api"])
        self.assertIn("--slurp", args)
        self.assertIn("repos/openOODA/openOODA/issues?state=all&labels="
                      "finding&per_page=100", args)

    def test_empty_page_is_absent(self):
        url, _ = self.find("[[]]")
        self.assertEqual(url, "")

    def test_empty_raw_refuses(self):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(stdout="")):
            with self.assertRaises(fg.FindingError):
                self.api().find_existing("m")

    def test_human_marker_not_counted(self):
        marker = pf.MARKER.format("cd" * 32)
        url, _ = self.find(json.dumps([[bot_issue(
            marker, login="mallory", utype="User", body=marker)]]), marker)
        self.assertEqual(url, "")

    def test_other_bot_marker_not_counted(self):
        marker = pf.MARKER.format("ef" * 32)
        url, _ = self.find(json.dumps([[bot_issue(
            marker, login="dependabot[bot]", body=marker)]]), marker)
        self.assertEqual(url, "")

    def test_marker_needs_own_line(self):
        marker = pf.MARKER.format("12" * 32)
        issue = bot_issue(marker, body=f"prefix {marker}")
        url, _ = self.find(json.dumps([[issue]]), marker)
        self.assertEqual(url, "")

    def test_pull_request_excluded(self):
        marker = pf.MARKER.format("56" * 32)
        issue = bot_issue(marker)
        issue["pull_request"] = {"url": "x"}
        url, _ = self.find(json.dumps([[issue]]), marker)
        self.assertEqual(url, "")

    def test_matching_issue_bad_url_refuses(self):
        marker = pf.MARKER.format("34" * 32)
        issue = bot_issue(marker, url="https://evil.example/x")
        with mock.patch.object(fg.subprocess, "run",
                               return_value=slurp([issue])):
            with self.assertRaises(fg.FindingError):
                self.api().find_existing(marker)

    def test_create_issue_uses_stdin_json(self):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(
                                   stdout='{"html_url":"' + ISSUE_URL + '"}')
                               ) as run:
            url = self.api().create_issue("t", "b\nody",
                                          ["finding", "opt-out"])
        self.assertEqual(url, ISSUE_URL)
        args, kwargs = run.call_args
        self.assertEqual(args[0][:2], ["gh", "api"])
        self.assertIn("--input", args[0])
        sent = json.loads(kwargs["input"])
        self.assertEqual(sent["labels"], ["finding", "opt-out"])
        self.assertEqual(sent["body"], "b\nody")

    def test_create_issue_bad_url_refuses(self):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(
                                   stdout='{"html_url":""}')):
            with self.assertRaises(fg.FindingError):
                self.api().create_issue("t", "b", ["finding"])

    def test_create_issue_nonobject_refuses(self):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(stdout='[1]')):
            with self.assertRaises(fg.FindingError):
                self.api().create_issue("t", "b", ["finding"])

    def test_create_issue_invalid_json_refuses(self):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(stdout='oops')):
            with self.assertRaises(fg.FindingError):
                self.api().create_issue("t", "b", ["finding"])

    def test_gh_failure_refuses(self):
        with mock.patch.object(fg.subprocess, "run",
                               return_value=gh_result(rc=1, stderr="leak")):
            with self.assertRaises(fg.FindingError):
                self.api().find_existing("m")

    def test_slug_required(self):
        with self.assertRaises(fg.FindingError):
            fg.GhApi("tok", "")
        with self.assertRaises(fg.FindingError):
            fg.GhApi("tok", "Bad_Slug!")


if __name__ == "__main__":
    unittest.main()
