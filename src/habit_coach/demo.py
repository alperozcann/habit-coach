import random
from datetime import date, timedelta

from habit_coach.database import add_habit, list_habits, log_habit

DEMO_HABITS = [
    ("Su İç", "habit", 0.85),
    ("Spor Yap", "habit", 0.5),
    ("Python çalış", "study", 0.7),
]


def seed_demo(conn):
    """Örnek alışkanlıklar ve son 4 haftalık rastgele kayıt ekler."""
    rng = random.Random(42)
    existing = {h["name"] for h in list_habits(conn)}
    for name, kind, chance in DEMO_HABITS:
        if name not in existing:
            add_habit(conn, name, kind)
    today = date.today()
    for h in list_habits(conn):
        chance = next((c for n, _, c in DEMO_HABITS if n == h["name"]), 0.7)
        for offset in range(0, 28):
            if rng.random() < chance:
                minutes = rng.choice([30, 45, 60, 90]) if h["kind"] == "study" else 0
                log_habit(conn, h["id"], (today - timedelta(days=offset)).isoformat(), minutes)