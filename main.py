import argparse
import sys
from pathlib import Path

# Make the src/ layout importable without installing the package
sys.path.insert(0, str(Path(__file__).parent / "src"))


def main():
    parser = argparse.ArgumentParser(
        prog="dfir-toolkit",
        description="DFIR Toolkit: collection, parsing and timeline building",
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("collect", help="Collect forensic artifacts (not implemented yet)")
    sub.add_parser("parse", help="Parse logs and artifacts (not implemented yet)")
    sub.add_parser("timeline", help="Build a timeline (not implemented yet)")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 0

    print(f"'{args.command}' is not implemented yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
