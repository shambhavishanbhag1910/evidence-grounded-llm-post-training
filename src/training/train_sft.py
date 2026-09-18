"""Validated SFT training entry point.

This command intentionally fails fast when optional ML dependencies or data are absent.
"""

import argparse
import json
from pathlib import Path

from src.data.validate_dataset import validate_jsonl


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True, type=Path)
    args = parser.parse_args()
    errors = validate_jsonl(args.dataset)
    if errors:
        raise SystemExit("Dataset validation failed:\n" + "\n".join(errors))
    records = args.dataset.read_text(encoding="utf-8").splitlines()
    print(
        json.dumps({"status": "validated", "examples": len(records), "next": "configure Trainer"})
    )


if __name__ == "__main__":
    main()
