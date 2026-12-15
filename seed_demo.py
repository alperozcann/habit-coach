import sys
import random
from datetime import date, timedelta

sys.path.insert(0, "src")

from habit_coach.database import get_connection, init_db, list_habits, log_habit

random.seed(42)  # her çalıştırmada aynı sonuç

conn = get_connection()
init_db(conn)

today = date.today()

for habit in list_habits(conn):
    for offset in range(1, 28):  # dünden başlayıp 27 gün geriye
        day = (today - timedelta(days=offset)).isoformat()

        # her alışkanlık için farklı tutarlılık
        chance = {"Su İç": 0.85, "Spor Yap": 0.5}.get(habit["name"], 0.7)

        if random.random() < chance:
            minutes = random.choice([30, 45, 60, 90]) if habit["kind"] == "study" else 0
            log_habit(conn, habit["id"], day, minutes)

print("Demo verisi eklendi.")