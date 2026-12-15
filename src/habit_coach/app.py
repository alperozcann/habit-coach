import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st

from habit_coach.analytics import current_streak, longest_streak, completion_rate
from habit_coach.database import (
    get_connection, init_db, add_habit, log_habit, list_habits, get_logs,
)
from habit_coach.demo import seed_demo
from habit_coach.report import build_stats, template_report

st.set_page_config(page_title="Habit Coach", page_icon="✅")
st.title("✅ Habit Coach")

conn = get_connection()
init_db(conn)

# --- Yan panel: yeni alışkanlık ekle ---
with st.sidebar:
    st.header("Yeni alışkanlık")
    name = st.text_input("Ad")
    kind_label = st.selectbox("Tür", ["Alışkanlık", "Ders çalışma"])
    if st.button("Ekle"):
        if name.strip():
            try:
                add_habit(conn, name.strip(), "study" if kind_label == "Ders çalışma" else "habit")
                st.rerun()
            except Exception:
                st.error("Bu isimde bir alışkanlık zaten var.")
        else:
            st.warning("Bir ad yaz.")

habits = list_habits(conn)

if not habits:
    st.info("Başlamak için soldan bir alışkanlık ekle.")
    if st.button("Demo verisi yükle"):
        seed_demo(conn)
        st.rerun()
    st.stop()

# --- Bugünü işaretle ---
st.subheader("Bugün")
today = date.today()
for h in habits:
    logs = get_logs(conn, h["id"])
    done_days = [row["day"] for row in logs]
    minutes_by_day = {row["day"]: row["minutes"] for row in logs}
    done_today = today.isoformat() in done_days

    col1, col2, col3 = st.columns([3, 2, 2])
    col1.markdown(f"**{h['name']}**")
    col2.write(f"🔥 Seri: {current_streak(done_days)} gün")

    if h["kind"] == "study":
        saved = minutes_by_day.get(today.isoformat(), 0)
        minutes = col3.number_input(
            "Dakika", min_value=0, step=5, value=saved,
            key=f"min_{h['id']}", label_visibility="collapsed",
        )
        if col3.button("Kaydet", key=f"save_{h['id']}"):
            log_habit(conn, h["id"], today.isoformat(), minutes)
            st.rerun()
        col3.caption(f"Bugün kayıtlı: {saved} dk")
    else:
        if done_today:
            col3.success("Yapıldı ✓")
        elif col3.button("Yaptım", key=f"done_{h['id']}"):
            log_habit(conn, h["id"], today.isoformat(), 0)
            st.rerun()

# --- İstatistikler ---
st.subheader("Son 30 gün")
for h in habits:
    done_days = [row["day"] for row in get_logs(conn, h["id"])]
    rate = completion_rate(done_days, today - timedelta(days=29), today)
    st.write(f"**{h['name']}**: %{rate * 100:.0f} tamamlama, en uzun seri {longest_streak(done_days)} gün")
    if h["kind"] == "study":
        week_start = (today - timedelta(days=6)).isoformat()
        total = sum(r["minutes"] for r in get_logs(conn, h["id"]) if r["day"] >= week_start)
        st.caption(f"Son 7 gün toplam: {total} dk")
    st.progress(rate)
# --- Haftalık rapor ---
st.subheader("Haftalık rapor")
stats = [
    build_stats(h["name"], [row["day"] for row in get_logs(conn, h["id"])])
    for h in habits
]
st.markdown(template_report(stats))