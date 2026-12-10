"""Заміри швидкодії API для розділу 4 курсової.

Запуск (сервер має працювати на http://localhost:8000):
    python -m eval.run_perf

Скрипт попросить email і пароль акаунта. Краще взяти демо-акаунт:
запитання до асистента зберігаються в його історії чату.
Результат друкується таблицею і зберігається в eval/perf_results.csv.
"""

import csv
import getpass
import os
import statistics
import time

import httpx

BASE = os.environ.get("PERF_BASE_URL", "http://localhost:8000/api/v1")
REPEATS = 10        # для звичайних ендпоінтів
CHAT_REPEATS = 3    # асистент: ліміт 20 запитів за 10 хв

PLAIN = [
    ("Статистика за місяць", "GET", "/stats/month", {"params": {"month": time.strftime("%Y-%m")}}),
    ("Список операцій (50)", "GET", "/transactions/", {"params": {"per_page": 50}}),
    ("Підказка категорії", "GET", "/transactions/suggest-category", {"params": {"note": "кава з подругою"}}),
    ("Розбір фрази", "POST", "/transactions/parse", {"json": {"text": "вчора таксі 230"}}),
]
CHAT = [
    ("Асистент: числове (SQL)", "Скільки я витратила на продукти цього місяця?"),
    ("Асистент: змістове (RAG)", "Що я купувала, коли була втомлена?"),
    ("Асистент: комбіноване (гібрид)", "Скільки пішло на імпульсивні покупки?"),
]


def main() -> None:
    email = input("Email: ").strip()
    password = getpass.getpass("Пароль: ")
    with httpx.Client(base_url=BASE, timeout=120) as client:
        r = client.post("/auth/login", json={"email": email, "password": password})
        r.raise_for_status()
        client.headers["Authorization"] = f"Bearer {r.json()['access_token']}"

        rows = []
        for name, method, path, kw in PLAIN:
            client.request(method, path, **kw)  # прогрів
            times = []
            for _ in range(REPEATS):
                t = time.perf_counter()
                client.request(method, path, **kw).raise_for_status()
                times.append((time.perf_counter() - t) * 1000)
            rows.append((name, statistics.median(times), min(times), max(times), ""))

        for name, question in CHAT:
            times, tools = [], []
            for _ in range(CHAT_REPEATS):
                t = time.perf_counter()
                resp = client.post("/chat/", json={"message": question})
                resp.raise_for_status()
                times.append((time.perf_counter() - t) * 1000)
                tc = resp.json()["message"].get("tool_call") or {}
                tools.append(f"{tc.get('name', '—')} ({tc.get('duration_ms', '—')} мс)")
            rows.append((name, statistics.median(times), min(times), max(times), "; ".join(tools)))

    print(f"\n{'Запит':34} {'медіана, мс':>12} {'мін':>8} {'макс':>8}  інструмент")
    for name, med, lo, hi, tool in rows:
        print(f"{name:34} {med:12.0f} {lo:8.0f} {hi:8.0f}  {tool}")
    out = os.path.join(os.path.dirname(__file__), "perf_results.csv")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["запит", "медіана, мс", "мін, мс", "макс, мс", "інструмент (час інструмента)"])
        for name, med, lo, hi, tool in rows:
            w.writerow([name, round(med), round(lo), round(hi), tool])
    print(f"\nЗбережено: {out}")


if __name__ == "__main__":
    main()
