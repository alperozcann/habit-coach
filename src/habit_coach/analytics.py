from collections import Counter
from datetime import date, timedelta


def _to_dates(days):
    """'2026-12-14' gibi metinleri tarih nesnesine çevirir, tekrarları atar."""
    return sorted({date.fromisoformat(d) for d in days})


def current_streak(days, today=None):
    """Bugüne (veya dünden) kadar kesintisiz kaç gün yapıldığını döndürür.

    Bugün henüz işaretlenmediyse seri bozulmuş sayılmaz,
    dünden geriye doğru sayılır.
    """
    today = today or date.today()
    done = set(_to_dates(days))

    if today in done:
        cursor = today
    elif today - timedelta(days=1) in done:
        cursor = today - timedelta(days=1)
    else:
        return 0

    streak = 0
    while cursor in done:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def longest_streak(days):
    """Tüm zamanların en uzun kesintisiz serisini döndürür."""
    ordered = _to_dates(days)
    if not ordered:
        return 0

    longest = current = 1
    for prev, nxt in zip(ordered, ordered[1:]):
        if (nxt - prev).days == 1:
            current += 1
        else:
            current = 1
        longest = max(longest, current)
    return longest


def completion_rate(days, start, end):
    """start ve end arasındaki (dahil) günlerde yapılma oranını döndürür (0.0 - 1.0)."""
    total = (end - start).days + 1
    if total <= 0:
        return 0.0
    done = [d for d in _to_dates(days) if start <= d <= end]
    return len(done) / total
def best_weekday(days):
    """En çok yapılan haftanın gününü döndürür (0=Pazartesi ... 6=Pazar).
    Hiç kayıt yoksa None döndürür."""
    ordered = _to_dates(days)
    if not ordered:
        return None
    counts = Counter(d.weekday() for d in ordered)
    return counts.most_common(1)[0][0]