"""DPO dataset preflight entry point."""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True, type=Path)
    args = parser.parse_args()
    records = [json.loads(line) for line in args.dataset.read_text(encoding="utf-8").splitlines()]
    required = {"prompt", "chosen", "rejected"}
    invalid = [index for index, record in enumerate(records, 1) if not required <= record.keys()]
    if invalid:
        raise SystemExit(f"Invalid preference records at lines: {invalid}")
    print(
        json.dumps(
            {"status": "validated", "examples": len(records), "next": "configure DPOTrainer"}
        )
    )


if __name__ == "__main__":
    main()
