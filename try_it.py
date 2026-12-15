import sys
sys.path.insert(0, "src")

from habit_coach.database import (
    get_connection, init_db, add_habit, log_habit, list_habits, get_logs
)

conn = get_connection("deneme.db")
init_db(conn)

try:
    add_habit(conn, "Su iç")
    add_habit(conn, "Matematik çalış", kind="study")
except Exception as e:
    print("Zaten eklenmiş:", e)

log_habit(conn, 1, "2026-12-13", 0)
log_habit(conn, 1, "2026-12-14", 0)
log_habit(conn, 2, "2026-12-14", 45)

for h in list_habits(conn):
    print(dict(h))

for log in get_logs(conn, 2):
    print(dict(log))