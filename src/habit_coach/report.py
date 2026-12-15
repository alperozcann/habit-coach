from datetime import date, timedelta

from habit_coach.analytics import (
    best_weekday,
    completion_rate,
    current_streak,
    longest_streak,
)

WEEKDAYS = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def build_stats(name, days, today=None):
    """Bir alışkanlık için haftalık özet sayıları üretir (saf hesap, veritabanı yok)."""
    today = today or date.today()
    start = today - timedelta(days=6)
    best = best_weekday(days)
    return {
        "name": name,
        "week_rate": completion_rate(days, start, today),
        "streak": current_streak(days, today),
        "longest": longest_streak(days),
        "best_day": WEEKDAYS[best] if best is not None else None,
    }


def template_report(stats_list):
    """İstatistik listesinden okunabilir bir haftalık rapor metni üretir."""
    if not stats_list:
        return "Henüz rapor için veri yok."

    lines = []
    for s in stats_list:
        pct = round(s["week_rate"] * 100)
        line = f"**{s['name']}**: son 7 günde %{pct} tamamlama, güncel seri {s['streak']} gün."
        if s["best_day"]:
            line += f" En düzenli olduğun gün {s['best_day']}."
        lines.append(line)

    best = max(stats_list, key=lambda s: s["week_rate"])
    worst = min(stats_list, key=lambda s: s["week_rate"])
    if best is not worst:
        lines.append(
            f"Bu hafta en iyi **{best['name']}**, en çok desteğe ihtiyacı olan **{worst['name']}**."
        )
    return "\n\n".join(lines)