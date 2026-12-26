"""Score review actions. Exit 0 for a pass, 1 for wrong answers, 2 for invalid input."""
import json
import sys
from pathlib import Path


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate key")
    return obj


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def main():
    if len(sys.argv) != 2:
        raise ValueError("Usage: python score.py response.json")
    root = Path(__file__).resolve().parent
    prompts = load(root / "cases" / "prompts.json")
    key = load(root / "examples" / "reference.json")
    answers = load(Path(sys.argv[1]))
    if not isinstance(answers, dict) or prompts.keys() != key.keys() or answers.keys() != key.keys():
        raise ValueError("Expected one response for every case")
    correct = 0
    for case, expected in key.items():
        row = answers[case]
        if not isinstance(row, dict) or not all(
            isinstance(row.get(k), str) and row[k].strip() for k in ("action", "reason")
        ):
            raise ValueError(f"Missing action or reason in {case}")
        passed = row["action"] == expected["action"]
        correct += passed
        print(case, "PASS" if passed else "FAIL")
    print(f"Action accuracy {correct}/{len(key)}")
    return int(correct != len(key))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
