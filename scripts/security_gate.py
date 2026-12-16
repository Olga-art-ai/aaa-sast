#!/usr/bin/env python3
"""Security Gate: fail if the Semgrep SARIF contains CWE-classified findings."""

import json
import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/security_gate.py <semgrep.sarif>")
        return 2

    sarif_path = Path(sys.argv[1])
    if not sarif_path.is_file():
        print(f"::error::SARIF file not found: {sarif_path}")
        return 2

    try:
        sarif = json.loads(sarif_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"::error::Cannot read SARIF: {exc}")
        return 2

    failures = []
    for run in sarif.get("runs", []):
        rules = {
            rule.get("id"): rule
            for rule in run.get("tool", {}).get("driver", {}).get("rules", [])
        }
        for result in run.get("results", []):
            rule = rules.get(result.get("ruleId"), {})
            tags = rule.get("properties", {}).get("tags", [])

            cwes = []
            for tag in tags:
                match = re.search(r"CWE-\d+", str(tag))
                if match:
                    cwes.append(match.group(0))
            cwes = sorted(set(cwes))
            if not cwes:
                continue

            locations = result.get("locations") or [{}]
            location = locations[0].get("physicalLocation", {})
            uri = location.get("artifactLocation", {}).get("uri", "unknown")
            line = location.get("region", {}).get("startLine", "?")
            message = result.get("message", {}).get("text", "no message")
            failures.append(
                {
                    "cwes": ", ".join(cwes),
                    "rule": result.get("ruleId", "unknown"),
                    "uri": uri,
                    "line": line,
                    "message": message,
                }
            )

    if failures:
        print(f"Security Gate: FAILED - {len(failures)} CWE-classified finding(s):")
        for item in failures:
            print(
                f"::error::CWE finding: {item['cwes']} | {item['rule']} | "
                f"{item['uri']}:{item['line']} | {item['message']}"
            )
        return 1

    print("Security Gate: PASSED - no CWE-classified findings.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
