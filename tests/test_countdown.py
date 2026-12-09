"""Test exact countdown boundaries and human-readable formatting."""

from datetime import datetime, timedelta

from dooms.countdown import format_remaining, remaining_parts


def test_exact_target_reports_arrival() -> None:
    target = datetime(2026, 12, 18)
    assert remaining_parts(target, target) == (0, 0, 0, 0)
    assert format_remaining(target, target) == "DOOM HAS ARRIVED"


def test_one_second_before_target() -> None:
    target = datetime(2026, 12, 18)
    now = target - timedelta(seconds=1)
    assert remaining_parts(now, target) == (0, 0, 0, 1)
    assert format_remaining(now, target) == "0d 00h 00m 01s"


def test_one_day_before_target() -> None:
    target = datetime(2026, 12, 18)
    now = target - timedelta(days=1)
    assert remaining_parts(now, target) == (1, 0, 0, 0)
    assert format_remaining(now, target) == "1d 00h 00m 00s"


def test_after_target_reports_arrival() -> None:
    target = datetime(2026, 12, 18)
    now = target + timedelta(seconds=1)
    assert remaining_parts(now, target) == (0, 0, 0, 0)
    assert format_remaining(now, target) == "DOOM HAS ARRIVED"
