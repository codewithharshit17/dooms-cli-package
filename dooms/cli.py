"""Implement argument parsing, full-screen Rich rendering, and CLI shutdown."""

import argparse
from datetime import datetime
import shutil
import time

from rich.console import Console
from rich.live import Live
from rich.text import Text

from . import __version__
from .banner import render_banner
from .config import (
    FPS,
    MIN_TERMINAL_HEIGHT,
    MIN_TERMINAL_WIDTH,
    QUOTE_INTERVAL_SECONDS,
    QUOTES,
    TARGET,
)
from .countdown import format_remaining
from .smoke import create_particles, particle_grid, render_smoke, update_particles


def _localize(value: datetime) -> datetime:
    timezone = datetime.now().astimezone().tzinfo
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone)
    return value.astimezone(timezone)


def _parse_target(value: str) -> datetime:
    """Parse a local date or local date-time supplied to ``--target``."""
    formats = ("%Y-%m-%d", "%Y-%m-%dT%H:%M")
    for date_format in formats:
        try:
            return _localize(datetime.strptime(value, date_format))
        except ValueError:
            continue
    raise argparse.ArgumentTypeError(
        "target must be YYYY-MM-DD or YYYY-MM-DDTHH:MM"
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dooms",
        description="Watch the local countdown to DOOM with green terminal smoke.",
    )
    parser.add_argument(
        "--target",
        type=_parse_target,
        default=TARGET,
        metavar="YYYY-MM-DD[THH:MM]",
        help="override the local target date or date-time",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def _overlay_centered(background: Text, value: str, width: int, style: str) -> Text:
    if not value or width < 1:
        return background
    value = value[:width]
    start = max(0, (width - len(value)) // 2)
    end = start + len(value)
    result = Text()
    result.append(background[:start])
    result.append(value, style=style)
    result.append(background[end:])
    return result


def _render_view(
    smoke_rows: tuple[Text, ...],
    banner: str,
    remaining: str,
    quote: str,
    width: int,
    height: int,
) -> Text:
    rows = list(smoke_rows)
    banner_lines = [line.rstrip() for line in banner.splitlines() if line.strip()]
    banner_start = max(0, (height // 2) - len(banner_lines) - 3)
    for offset, line in enumerate(banner_lines):
        row = banner_start + offset
        if row < height:
            rows[row] = _overlay_centered(rows[row], line, width, "bold bright_green")

    countdown_row = min(height - 1, max(0, height // 2 + 1))
    rows[countdown_row] = _overlay_centered(
        rows[countdown_row], remaining, width, "bold white"
    )
    quote_row = min(height - 1, countdown_row + 2)
    rows[quote_row] = _overlay_centered(rows[quote_row], quote, width, "italic green")
    footer = "Ctrl+C to avert doom"
    rows[-1] = _overlay_centered(rows[-1], footer, width, "dim green")

    view = Text()
    for index, row in enumerate(rows):
        if index:
            view.append("\n")
        view.append(row)
    return view


def main() -> int:
    """Run the full-screen countdown and return a process exit code."""
    parser = _build_parser()
    arguments = parser.parse_args()
    console = Console()
    terminal = shutil.get_terminal_size((80, 24))
    width, height = terminal.columns, terminal.lines
    if width < MIN_TERMINAL_WIDTH or height < MIN_TERMINAL_HEIGHT:
        console.print("Please enlarge your terminal")
        return 1

    particles = create_particles(width, height)
    banner = render_banner()
    frame = 0
    try:
        with Live(console=console, screen=True, refresh_per_second=FPS) as live:
            while True:
                now = datetime.now().astimezone()
                grid = particle_grid(particles, width, height)
                smoke_rows = render_smoke(grid)
                quote_index = int(now.timestamp() // QUOTE_INTERVAL_SECONDS) % len(QUOTES)
                live.update(
                    _render_view(
                        smoke_rows,
                        banner,
                        format_remaining(now, arguments.target),
                        QUOTES[quote_index],
                        width,
                        height,
                    )
                )
                particles = update_particles(particles, width, height, frame)
                frame += 1
                time.sleep(1 / FPS)
    except KeyboardInterrupt:
        console.print("Doom averted. For now.")
        return 0

    return 0
