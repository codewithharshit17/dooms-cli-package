"""Provide the ``python -m dooms`` entry point for the command-line app."""

from .cli import main


if __name__ == "__main__":
    raise SystemExit(main())
