"""Command line entry point for exporting Huh."""

import argparse
from pathlib import Path

from huh import export_plugin, skill_text


def main() -> int:
    parser = argparse.ArgumentParser(prog="huh", description="Inspect or export Huh.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("skill", help="Print the portable skill instructions")
    export = sub.add_parser("export", help="Export to a new plugin directory")
    export.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.command == "export":
        try:
            print(export_plugin(args.destination))
        except FileExistsError:
            parser.error("destination already exists; choose a new directory")
    else:
        print(skill_text(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
