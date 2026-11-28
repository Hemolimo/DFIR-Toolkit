import argparse
import sys
from pathlib import Path

# Make the src/ layout importable without installing the package
sys.path.insert(0, str(Path(__file__).parent / "src"))


def cmd_parse(args):
    from dfir_toolkit.parsers.evtx_parser import parse_evtx, export

    src = Path(args.input)
    if not src.is_file():
        print(f"Input file not found: {src}")
        return 1
    out = args.out or src.with_suffix("." + args.format).name
    count = export(parse_evtx(src), out, args.format)
    print(f"Wrote {count} events to {out}")
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="dfir-toolkit",
        description="DFIR Toolkit: collection, parsing and timeline building",
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("collect", help="Collect forensic artifacts (not implemented yet)")

    p = sub.add_parser("parse", help="Parse an .evtx log to CSV or JSON Lines")
    p.add_argument("input", help="Path to an .evtx file")
    p.add_argument("--format", choices=["csv", "json"], default="csv")
    p.add_argument("--out", help="Output file (default: <input name>.<format>)")
    p.set_defaults(func=cmd_parse)

    sub.add_parser("timeline", help="Build a timeline (not implemented yet)")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 0
    if hasattr(args, "func"):
        return args.func(args)
    print(f"'{args.command}' is not implemented yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
