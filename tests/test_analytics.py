from datetime import date

import pytest

from habit_coach.analytics import current_streak, longest_streak, completion_rate, best_weekday

TODAY = date(2026, 12, 15)

def test_current_streak_empty():
    assert current_streak([], today=TODAY) == 0


def test_current_streak_includes_today():
    days = ["2026-12-13", "2026-12-14", "2026-12-15"]
    assert current_streak(days, today=TODAY) == 3


def test_current_streak_alive_if_yesterday_done():
    days = ["2026-12-13", "2026-12-14"]
    assert current_streak(days, today=TODAY) == 2


def test_current_streak_broken():
    days = ["2026-12-10", "2026-12-11"]
    assert current_streak(days, today=TODAY) == 0


def test_current_streak_ignores_duplicates():
    days = ["2026-12-14", "2026-12-14", "2026-12-15"]
    assert current_streak(days, today=TODAY) == 2


def test_longest_streak():
    days = ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-10", "2026-12-11"]
    assert longest_streak(days) == 3


def test_longest_streak_empty():
    assert longest_streak([]) == 0


def test_completion_rate():
    days = ["2026-12-09", "2026-12-11", "2026-12-15"]
    rate = completion_rate(days, date(2026, 12, 9), date(2026, 12, 15))
    assert rate == pytest.approx(3 / 7)

def test_best_weekday():
    days = ["2026-12-07", "2026-12-14", "2026-12-15"]  # iki Pazartesi, bir Salı
    assert best_weekday(days) == 0


def test_best_weekday_empty():
    assert best_weekday([]) is None