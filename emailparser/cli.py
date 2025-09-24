import argparse
import json
import csv
from pathlib import Path
from . import parser

def main():
    parser_arg = argparse.ArgumentParser(
        description="Parse .eml email files into JSON or CSV."
    )
    parser_arg.add_argument(
        "input",
        help="Path to the .eml email file to parse."
    )
    parser_arg.add_argument(
        "--output",
        help="Path to save the parsed output file.",
        required=True,
    )
    parser_arg.add_argument(
        "--csv",
        action="store_true",
        help="Export output as CSV instead of JSON.",
    )

    args = parser_arg.parse_args()

    # Parse the email
    parsed = parser.parse_email(args.input)

    # Ensure output directory exists
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)

    if args.csv:
        # Save as CSV
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=parsed.keys())
            writer.writeheader()
            writer.writerow(parsed)
    else:
        # Save as JSON
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(parsed, f, indent=2)


if __name__ == "__main__":
    main()
