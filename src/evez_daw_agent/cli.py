"""CLI entry point (console_scripts: evez-daw)."""
from .agent import main as _main


def main() -> int:
    return _main() or 0


main_cli = main

if __name__ == "__main__":
    raise SystemExit(main())
