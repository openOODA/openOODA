#!/usr/bin/env python3
"""Unit tests for publish_finding + finding_github — synthetic payloads only."""

import hashlib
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


def payload(**over):
    data = {
        "title": "compiler rejects pub field modifiers on structs",
        "manifest": "\n".join([
            "track=compiler-runtime",
            "class=valid-input-rejected",
            "caps=",
            "toolchain=ooda-compiler 0.43.0",
            "agent=devin-sidekick",
            "model=unknown",
        ]),
        "repro": (
            "pub struct Item { pub id: Int }\n"
            "pub fn main() -> Int {\n"
            "    return 0;\n"
            "}\n"
        ),
        "expected": "struct with pub fields compiles per spec.md",
        "actual": "check exits 1: undefined variable 'id'",
        "steps": "ooda-compiler check main.oo in three runs; all refused",
    }
    data.update(over)
    return json.dumps(data)


class FakeGitHub:
    def __init__(self, existing=""):
        self.existing = existing
        self.created = []

    def find_existing(self, marker):
        self.marker = marker
        return self.existing

    def create_issue(self, title, body, labels):
        self.created.append((title, body, labels))
        return ISSUE_URL


class ValidateHappy(unittest.TestCase):
    def test_valid_payload_fields(self):
        f = pf.validate_payload(payload())
        self.assertTrue(f.title.startswith("[finding] "))
        self.assertEqual(f.track, "compiler-runtime")
        self.assertEqual(f.labels, ("finding",))
        self.assertIn("```oo\n", f.body)
        self.assertIn("```text\ntrack=compiler-runtime\n", f.body)
        for head in ("## Expected", "## Actual", "## Reproduction steps"):
            self.assertIn(head, f.body)
        self.assertIn("Apache-2.0", f.body)
        self.assertEqual(f.body.count("<!-- openooda-finding:"), 1)
        self.assertIn(pf.MARKER.format(f.fingerprint), f.body)

    def test_fingerprint_matches_spec_hash(self):
        f = pf.validate_payload(payload())
        repro = json.loads(payload())["repro"].rstrip("\n") + "\n"
        want = hashlib.sha256(
            ("compiler-runtime" + "\x00" + repro).encode()).hexdigest()
        self.assertEqual(f.fingerprint, want)

    def test_opt_out_label(self):
        f = pf.validate_payload(payload(opt_out=True))
        self.assertEqual(f.labels, ("finding", "opt-out"))

    def test_crlf_normalization(self):
        f = pf.validate_payload(payload(repro="line1\r\nline2\r\n"))
        self.assertIn("line1\nline2\n```", f.body)

    def test_evidence_stays_literal(self):
        raw = payload(expected="## Actual\n\nforged heading\n```\nclose")
        f = pf.validate_payload(raw)
        self.assertIn("```", f.body)          # dynamic fence chosen
        self.assertIn("forged heading", f.body)  # kept literal, not rejected
        self.assertIn("````\n", f.body)          # fence longer than inner run

    def test_manifest_canonicalized(self):
        f = pf.validate_payload(
            payload(manifest=json.loads(payload())["manifest"]
                    .replace("caps=", "caps= ")))
        self.assertIn("```text\ntrack=compiler-runtime\nclass="
                      "valid-input-rejected\ncaps=\n", f.body)


class ValidateRefusal(unittest.TestCase):
    def refuse(self, raw):
        with self.assertRaises(fg.FindingError):
            pf.validate_payload(raw)

    def test_not_json(self):
        self.refuse("not json")

    def test_duplicate_key(self):
        raw = '{"title":"a","title":"b","manifest":"m","repro":"r",' \
              '"expected":"e","actual":"a","steps":"s"}'
        self.refuse(raw)

    def test_unknown_key(self):
        self.refuse(payload(reporter="mallory"))

    def test_missing_key(self):
        data = json.loads(payload())
        del data["steps"]
        self.refuse(json.dumps(data))

    def test_empty_required(self):
        self.refuse(payload(expected="  "))

    def test_wrong_track(self):
        m = json.loads(payload())["manifest"].replace(
            "compiler-runtime", "capability-escape")
        self.refuse(payload(manifest=m))

    def test_nonempty_caps(self):
        m = json.loads(payload())["manifest"].replace(
            "caps=", "caps=FsRead:/tmp")
        self.refuse(payload(manifest=m))

    def test_manifest_five_lines(self):
        m = json.loads(payload())["manifest"].rsplit("\n", 1)[0]
        self.refuse(payload(manifest=m))

    def test_manifest_extra_key(self):
        self.refuse(payload(manifest=json.loads(payload())["manifest"]
                            + "\nextra=1"))

    def test_manifest_blank_line(self):
        m = json.loads(payload())["manifest"].replace(
            "track=", "\ntrack=")
        self.refuse(payload(manifest=m))

    def test_manifest_spaced_key(self):
        m = json.loads(payload())["manifest"].replace(
            "track=", "track =")
        self.refuse(payload(manifest=m))

    def test_multiline_title(self):
        self.refuse(payload(title="one\ntwo"))

    def test_non_ascii(self):
        self.refuse(payload(title="caf\u00e9"))

    def test_control_char(self):
        self.refuse(payload(actual="bell\x07"))

    def test_marker_spoof(self):
        self.refuse(payload(steps="see <!-- openooda-finding:deadbeef -->"))

    def test_oversized_repro(self):
        self.refuse(payload(repro="x" * (pf.REPRO_CAP + 1)))

    def test_repro_fence_line(self):
        self.refuse(payload(repro="ok\n```\n```oo\ninjected\n"))

    def test_repro_indented_fence(self):
        self.refuse(payload(repro="ok\n   ```\nsneaky\n"))

    def test_repro_backticks_inline_ok(self):
        f = pf.validate_payload(payload(repro="// a `tick` inline\n"))
        self.assertIn("`tick`", f.body)

    def test_opt_out_type(self):
        self.refuse(payload(opt_out="yes"))


class PublishFlow(unittest.TestCase):
    def test_creates_once(self):
        gh = FakeGitHub()
        f = pf.validate_payload(payload())
        url = pf.publish(f, gh)
        self.assertEqual(url, ISSUE_URL)
        title, body, labels = gh.created[0]
        self.assertTrue(title.startswith("[finding] "))
        self.assertEqual(labels, ["finding"])

    def test_rerun_no_duplicate(self):
        f = pf.validate_payload(payload())
        pf.publish(f, FakeGitHub())
        gh2 = FakeGitHub(existing="https://x/issue/1")
        self.assertEqual(pf.publish(f, gh2), "https://x/issue/1")
        self.assertEqual(gh2.created, [])

    def test_repo_constant(self):
        self.assertEqual(fg.REPO, "openOODA/openOODA")


class Cli(unittest.TestCase):
    def run_main(self, argv, env):
        with mock.patch.dict(os.environ, env, clear=False):
            return pf.main(argv)

    def test_validate_mode(self):
        self.assertEqual(self.run_main(["x", "validate"],
                                       {"FINDING_PAYLOAD": payload()}), 0)

    def test_unknown_mode(self):
        self.assertEqual(self.run_main(["x", "exec"], {}), 2)

    def test_publish_needs_token(self):
        with mock.patch.dict(os.environ,
                             {"FINDING_PAYLOAD": payload()}, clear=False):
            os.environ.pop("FINDING_TOKEN", None)
            self.assertEqual(pf.main(["x", "publish"]), 2)

    def test_fingerprint_mismatch(self):
        env = {"FINDING_PAYLOAD": payload(), "FINDING_TOKEN": "t",
               "FINDING_FINGERPRINT": "0" * 64}
        self.assertEqual(self.run_main(["x", "publish"], env), 1)

    def test_missing_fingerprint_refuses_no_api(self):
        env = {"FINDING_PAYLOAD": payload(), "FINDING_TOKEN": "t",
               "FINDING_APP_SLUG": SLUG}
        with mock.patch.dict(os.environ, env, clear=False):
            os.environ.pop("FINDING_FINGERPRINT", None)
            with mock.patch.object(fg.subprocess, "run") as run:
                self.assertEqual(pf.main(["x", "publish"]), 1)
                run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
