"""Centralize the countdown target, visual constants, and original quotes."""

from datetime import datetime


_LOCAL_TIMEZONE = datetime.now().astimezone().tzinfo

# Verify this date and time against an official source before relying on it.
TARGET = datetime(2026, 12, 18, 0, 0, tzinfo=_LOCAL_TIMEZONE)

FPS = 12
QUOTE_INTERVAL_SECONDS = 6
MIN_TERMINAL_WIDTH = 60
MIN_TERMINAL_HEIGHT = 20

SMOKE_COLORS = (
    "grey30",
    "dark_green",
    "green4",
    "green",
    "bright_green",
)

QUOTES = [
    "The Avengers assembled. I expected a little more thunder.",
    "Heroes love a last stand; I prefer a first strike.",
    "Even the strongest shield eventually meets a sharper question.",
    "Your emergency protocol has become my evening entertainment.",
    "Hope is charming in small doses and useless at scale.",
    "The skies are guarded. The shadows are mine.",
    "Every team has a weak link; I brought a magnifying glass.",
    "Courage is admirable, especially when it arrives too late.",
    "The universe keeps a ledger, and I enjoy collecting debts.",
    "You call it a contingency plan. I call it a guest list.",
    "The Avengers assembled. I would have sent better invitations.",
    "When the lights go out, even legends look for a doorway.",
    "Your grand alliance has excellent branding and predictable habits.",
    "I do not need an army when panic is willing to enlist.",
]
