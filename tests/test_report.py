from datetime import date

from habit_coach.report import build_stats, template_report

TODAY = date(2026, 12, 15)


def test_build_stats():
    days = ["2026-12-13", "2026-12-14", "2026-12-15"]
    s = build_stats("Su İç", days, today=TODAY)
    assert s["streak"] == 3
    assert round(s["week_rate"], 2) == round(3 / 7, 2)


def test_template_report_empty():
    assert template_report([]) == "Henüz rapor için veri yok."


def test_template_report_mentions_habit():
    s = build_stats("Spor Yap", ["2026-12-15"], today=TODAY)
    assert "Spor Yap" in template_report([s])