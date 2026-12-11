"""Offline manifest policy validator. Does not authenticate evidence."""
import argparse
import json
import re
from pathlib import Path

BASE = ("acceptance", "tests", "dependencies", "security_privacy", "rollback")
EXTRA = ("staging", "independent_review")


def evaluate(data):
    if not isinstance(data, dict):
        return ["manifest must be an object"]
    errors = []
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        errors.append("schema_version must be 1")
    project = data.get("project")
    if not isinstance(project, str) or not project.strip():
        errors.append("project is required")
    commit = data.get("commit")
    if (not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit)
            or commit == "0" * 40):
        errors.append("commit must be a nonzero 40-character lowercase Git SHA")
    risk = data.get("risk")
    if risk not in ("standard", "high", "regulated"):
        errors.append("risk must be standard, high or regulated")
    required = BASE
    if risk in ("high", "regulated"):
        required += EXTRA
    if risk == "regulated":
        required += ("compliance_approval",)
    checks = data.get("checks")
    if not isinstance(checks, dict):
        return errors + ["checks must be an object"]
    for name in required:
        check = checks.get(name)
        if not isinstance(check, dict):
            errors.append(f"{name}: missing check")
            continue
        if check.get("status") != "pass":
            errors.append(f"{name}: status must be pass")
        evidence = check.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            errors.append(f"{name}: evidence reference required")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"INVALID: {exc}")
        return 2
    errors = evaluate(data)
    if errors:
        print("BLOCKED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("STRUCTURAL PASS: independently verify evidence before release.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
