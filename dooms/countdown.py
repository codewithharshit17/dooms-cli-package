"""Expose pure functions for calculating and formatting countdown values."""

from datetime import datetime


def remaining_parts(now: datetime, target: datetime) -> tuple[int, int, int, int]:
    """Return non-negative remaining days, hours, minutes, and seconds."""
    if now >= target:
        return 0, 0, 0, 0

    total_seconds = int((target - now).total_seconds())
    days, remainder = divmod(total_seconds, 86_400)
    hours, remainder = divmod(remainder, 3_600)
    minutes, seconds = divmod(remainder, 60)
    return days, hours, minutes, seconds


def format_remaining(now: datetime, target: datetime) -> str:
    """Format the remaining time or report that the target has arrived."""
    if now >= target:
        return "DOOM HAS ARRIVED"

    days, hours, minutes, seconds = remaining_parts(now, target)
    return f"{days}d {hours:02d}h {minutes:02d}m {seconds:02d}s"
