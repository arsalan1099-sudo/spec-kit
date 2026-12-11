import json
import tempfile
import unittest
from pathlib import Path

from release_gate import BASE, EXTRA, evaluate, main


def fixture(risk="standard"):
    return {
        "schema_version": 1, "project": "demo", "commit": "a" * 40,
        "risk": risk, "checks": {
            name: {"status": "pass", "evidence": "fixture-only"}
            for name in BASE
        },
    }


class GateTests(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(evaluate(fixture()), [])

    def test_high_requires_additional_checks(self):
        data = fixture("high")
        self.assertEqual(len(evaluate(data)), 2)
        for name in EXTRA:
            data["checks"][name] = {"status": "pass", "evidence": "fixture"}
        self.assertEqual(evaluate(data), [])

    def test_regulated_requires_compliance(self):
        data = fixture("regulated")
        for name in EXTRA:
            data["checks"][name] = {"status": "pass", "evidence": "fixture"}
        self.assertTrue(any("compliance_approval" in e for e in evaluate(data)))
        data["checks"]["compliance_approval"] = {"status": "pass", "evidence": "fixture"}
        self.assertEqual(evaluate(data), [])

    def test_fail_and_blank_evidence(self):
        data = fixture()
        data["checks"]["tests"] = {"status": "fail", "evidence": " "}
        self.assertEqual(len(evaluate(data)), 2)

    def test_bad_inputs(self):
        for value in (None, [], 1, {}):
            self.assertTrue(evaluate(value))
        data = fixture()
        data.update(commit="0" * 40, schema_version=True, risk=[])
        self.assertEqual(len(evaluate(data)), 3)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            path.write_text("not-json", encoding="utf-8")
            self.assertEqual(main([str(path)]), 2)
            path.write_text(json.dumps(fixture("high")), encoding="utf-8")
            self.assertEqual(main([str(path)]), 1)
            path.write_text(json.dumps(fixture()), encoding="utf-8")
            self.assertEqual(main([str(path)]), 0)


if __name__ == "__main__":
    unittest.main()
