"""Offline shipping exercise. Uses synthetic data only. Never sends a message."""

import argparse
import json
from pathlib import Path

# S1 is the fictional standard shipping policy from the clean code exercise.
INPUTS = (0, 4999, 5000, 5001, -1, True, 50.0, "5000", None, 2**63 - 1)
EVENTS = (
    ("a", "S1", 4999),
    ("a", "S1", 4999),
    ("b", "S1", 5000),
    ("c", "S1", 5001),
    ("c", "S1", 4999),
    ("d", "S1", True),
    ("e", "unknown", 5000),
)


def shipping_result(cents):
    """Use error names so different runtimes can return comparable JSON."""
    if type(cents) is not int:
        return "TypeError"
    if cents < 0:
        return "ValueError"
    return 499 if cents < 5000 else 0


def review_batch(events):
    """One decision per event ID, after the whole batch has been checked."""
    results = {}
    seen = {}
    for event_id, policy, cents in events:
        if not isinstance(event_id, str) or not event_id.strip():
            raise ValueError("Missing event ID")
        # Python compares True == 1 and 5000.0 == 5000. A replay must preserve types.
        payload = (policy, type(cents), cents)
        if event_id in seen:
            if seen[event_id] != payload:
                results[event_id] = {"hold": "Conflicting payloads"}
            continue
        seen[event_id] = payload
        if policy != "S1":
            results[event_id] = {"hold": "Unknown policy"}
            continue
        result = shipping_result(cents)
        if type(result) is int:
            results[event_id] = {"draft_fee_cents": result, "policy": policy}
        else:
            results[event_id] = {"hold": result}
    return results


def compare_port(outputs):
    """Compare a saved result array. No candidate code is loaded or executed."""
    if not isinstance(outputs, list) or len(outputs) != len(INPUTS):
        raise ValueError(f"Expected a JSON array of {len(INPUTS)} results")
    differences = []
    for index, (cents, actual) in enumerate(zip(INPUTS, outputs, strict=True)):
        expected = shipping_result(cents)
        if type(expected) is not type(actual) or actual != expected:
            differences.append({"index": index, "expected": expected, "actual": actual})
    return differences


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--inputs", action="store_true", help="print ordered JSON inputs")
    mode.add_argument(
        "--compare",
        type=Path,
        metavar="RESULTS.json",
        help="check a saved output array",
    )
    args = parser.parse_args(argv)
    if args.inputs:
        print(json.dumps(INPUTS))
    elif args.compare:
        try:
            outputs = json.loads(args.compare.read_text(encoding="utf8"))
            differences = compare_port(outputs)
        except (ValueError, OSError) as error:
            parser.error(str(error))
        print(json.dumps({"cases": len(INPUTS), "differences": differences}, indent=2))
        return int(bool(differences))
    else:
        print(json.dumps(review_batch(EVENTS), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
