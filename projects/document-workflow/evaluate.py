"""Evaluate the deterministic mock on authored fictional cases."""
import argparse
import json
from pathlib import Path

from workflow import MockBackend, process

ROOT = Path(__file__).resolve().parent


def evaluate():
    cases = json.loads((ROOT / "fixtures.json").read_text())
    rows = []
    for case in cases:
        out = process(case["document"], MockBackend())
        actual = {"asset_id": (out["extraction"] or {}).get("asset_id"),
                  "route": out["route"], "tool_status": out["tool_status"]}
        rows.append({"id": case["id"], "actual": actual, "expected": case["expected"],
                     "pass": actual == case["expected"]})
    accuracy = {field: sum(r["actual"][field] == r["expected"][field] for r in rows) / len(rows)
                for field in ("asset_id", "route", "tool_status")}
    return {"backend": "offline-mock", "n": len(rows),
            "exact_matches": sum(r["pass"] for r in rows), "field_accuracy": accuracy, "cases": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    report = evaluate()
    text = json.dumps(report, indent=2)
    if args.out:
        args.out.write_text(text + "\n")
    print(text)
    if report["exact_matches"] != report["n"]:
        raise SystemExit(1)
