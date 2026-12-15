# Habit Coach

![Tests](https://github.com/alperozcann/habit-coach/actions/workflows/tests.yml/badge.svg)
**[Canlı demo](https://habit-coach-z5o785u88cwhx7ipp5r4c6.streamlit.app)**

Alışkanlıklarını ve ders çalışma sürelerini takip eden, seri (streak) ve tamamlama
oranı hesaplayan küçük bir Python uygulaması.

![Ekran görüntüsü](docs/screenshot.png)

## Özellikler

- Alışkanlık ve ders çalışma (dakika) kaydı
- Güncel seri ve en uzun seri hesabı
- Son 30 gün tamamlama oranı
- SQLite ile yerel veri saklama
- pytest ile test edilmiş analiz katmanı
- Haftalık rapor (en düzenli gün, en iyi ve en zayıf alışkanlık)

## Kurulum

```bash
git clone https://github.com/alperozcann/habit-coach.git
cd habit-coach
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run src/habit_coach/app.py
```

Demo verisiyle denemek için uygulamada birkaç alışkanlık ekledikten sonra:

```bash
python seed_demo.py
```

## Testler

```bash
pytest
```

## Tasarım kararları

- **Analiz ve veritabanı ayrı:** `analytics.py` veritabanına dokunmaz, sadece tarih
  listesi alır. Bu yüzden saf fonksiyonlardan oluşur ve kolay test edilir.
- **SQLite:** Kurulum gerektirmez, tek kullanıcılı bir araç için yeterli.
- **UNIQUE (habit_id, day):** Aynı gün için çift kayıt veritabanı seviyesinde engellenir.
- **Esnek seri hesabı:** Bugün henüz işaretlenmediyse seri bozulmuş sayılmaz, dünden geriye sayılır.

## Yol haritası

- [ ] Yapay zekâ ile haftalık kişiselleştirilmiş rapor
- [ ] GitHub Actions ile otomatik test
- [ ] Canlı demo