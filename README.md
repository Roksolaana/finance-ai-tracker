# 📘 Крона

> Кросплатформний застосунок для обліку особистих фінансів з AI-асистентом, який відповідає на запитання природною мовою, а всі суми обчислює база даних.

Курсова робота на тему «Кросплатформний застосунок для обліку фінансів з гібридною системою аналізу даних на основі SQL та RAG».

---

## 👤 Автор

- **ПІБ**: Сеньків Роксолана
- **Група**: ФеІ-36с
- **Керівник**: Мисюк Р. В., доцент
- **Дата виконання**: жовтень – грудень 2026 (завершено 10.12.2026)

---

## 📌 Загальна інформація

- **Тип проєкту**: кросплатформний застосунок — веб-клієнт для комп'ютера, мобільний клієнт для iOS та Android і спільний сервер з REST API
- **Мови програмування**: Python 3.13 (сервер), TypeScript (клієнти), SQL
- **Фреймворки / бібліотеки**: FastAPI, SQLAlchemy (async), Alembic, PostgreSQL 16 + pgvector, fastembed; React 19, Vite, Tailwind CSS; React Native + Expo SDK 58; pytest
- **Мовна модель**: будь-який OpenAI-сумісний API з викликом інструментів (у роботі — Groq, `openai/gpt-oss-120b`)

---

## 🧠 Опис функціоналу

- 🔐 Реєстрація, вхід, зміна пароля, вихід на всіх пристроях, видалення акаунта; кожен користувач бачить лише власні дані
- 💸 Облік доходів і витрат: сума, категорія, дата, нотатка, теги настрою («стрес», «втома», «імпульс» тощо)
- ✍️ Введення своїми словами: фраза «вчора таксі 230, бо проспала» заповнює форму нової операції
- 🏷️ Підказка категорії за схожими власними записами (метод k найближчих сусідів, без мовної моделі)
- 📊 Огляд місяця, аналітика, порівняння з попереднім місяцем
- 🎯 Ліміти бюджету з історією змін і попередженням (на телефоні — системне сповіщення)
- 🔁 Регулярні платежі: підписки, гуртожиток, проїзний
- 🤖 AI-асистент з гібридною обробкою запитань: числові — SQL-агрегація, про зміст нотаток — семантичний пошук (RAG), комбіновані — пошук за змістом і сума в базі даних. Під відповіддю показано записи, на яких вона побудована
- 📱 Робота в браузері та на iOS / Android зі спільними даними та спільною історією розмови

---

## 🧱 Опис основних класів / файлів

| Клас / файл | Призначення |
|---|---|
| `backend/app/main.py` | Точка входу FastAPI: маршрути, міграції під час старту, роздача веб-клієнта |
| `backend/app/models.py` | ORM-моделі таблиць `users`, `transactions`, `budget_history`, `chat_messages` |
| `backend/app/schemas.py` | Pydantic-схеми запитів і відповідей API |
| `backend/app/routers/` | Ендпоінти: `auth`, `transactions`, `budgets`, `stats`, `chat` |
| `backend/app/tools.py` | П'ять інструментів, між якими обирає мовна модель |
| `backend/app/search.py` | Семантичний пошук записів за змістом нотаток і тегами |
| `backend/app/embeddings.py` | Векторні подання нотаток (fastembed) і пороги релевантності |
| `backend/app/llm.py` | Клієнт мовної моделі (OpenAI-сумісний API) |
| `backend/app/limits.py`, `recurring.py`, `categorize.py`, `parsing.py` | Ліміти, регулярні платежі, підказка категорії, розбір фраз |
| `backend/app/auth.py`, `ratelimit.py` | JWT, bcrypt, обмеження частоти запитів |
| `backend/migrations/` | Міграції схеми бази даних (Alembic) |
| `backend/tests/` | Автоматизовані тести (pytest, 176 тестів) |
| `backend/eval/` | Набір даних і скрипти оцінювання асистента, результати у CSV |
| `frontend/shared/` | Спільний пакет `@finance/shared`: типи даних і клієнт REST API |
| `frontend/desktop/` | Веб-клієнт (React, Vite, Tailwind CSS) |
| `frontend/mobile/` | Мобільний клієнт (React Native, Expo) |

Повна структура файлів і модулів — у додатку Б до курсової роботи.

---

## ▶️ Як запустити проєкт «з нуля»

### 1. Встановлення інструментів

- [Python 3.13](https://www.python.org/downloads/)
- [Node.js 20+](https://nodejs.org/) з npm
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) — для бази даних PostgreSQL з pgvector
- для асистента: ключ [Groq API](https://console.groq.com/keys) (безкоштовний). Без ключа працює все, крім асистента
- для телефона: застосунок **Expo Go** з App Store або Google Play

### 2. Клонування репозиторію

```bash
git clone https://github.com/Roksolaana/finance-ai-tracker.git
cd finance-ai-tracker
```

### 3. Створення `.env` файлу

```bash
cd backend
cp .env.example .env
```

У `.env` вставте `LLM_API_KEY` (ключ Groq). Решту можна не змінювати: ключ підпису токенів `JWT_SECRET` застосунок згенерує сам. Приклад:

```
DATABASE_URL=postgresql+asyncpg://finance_user:finance_pass@localhost:5433/finance_db
LLM_API_KEY=ваш_ключ
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-120b
```

### 4. Встановлення залежностей і запуск бази даних

```bash
# База даних (Docker Desktop має бути запущений)
docker compose up -d

# Сервер
python -m venv .venv
.venv\Scripts\activate        # Windows; на macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt

# Клієнти (з кореня репозиторію)
cd ..
npm install
cd frontend/desktop
npm run build
```

### 5. Запуск

```bash
# Сервер (з теки backend)
uvicorn app.main:app --host 0.0.0.0
```

Відкрийте **http://localhost:8000** і зареєструйтеся. Сервер віддає і API, і зібраний веб-клієнт. Перший запуск довший: один раз завантажується модель ембедингів (~220 МБ).

```bash
# Мобільний клієнт (телефон і комп'ютер в одній Wi-Fi мережі)
cd frontend/mobile
npx expo start --lan
```

Відскануйте QR-код камерою (iPhone) або в Expo Go (Android).

```bash
# Тести (з теки backend)
pip install -r requirements-dev.txt
pytest
```

---

## 🔌 API приклади

Інтерактивна документація всіх ендпоінтів (Swagger) — **http://localhost:8000/docs**. Усі адреси мають префікс `/api/v1`, а запити, крім реєстрації та входу, — заголовок `Authorization: Bearer <token>`.

### 🔐 Реєстрація та вхід

**POST /api/v1/auth/register**

```json
{ "email": "roksolana@example.com", "password": "12345678", "display_name": "Роксолана" }
```

**POST /api/v1/auth/login**

```json
{ "email": "roksolana@example.com", "password": "12345678" }
```

**Response:**

```json
{ "access_token": "jwt_token_here", "token_type": "bearer", "user": { "...": "..." } }
```

### 💸 Операції

**POST /api/v1/transactions/** — додати операцію (від'ємна сума — витрата)

```json
{ "amount": -230, "category": "транспорт", "note": "таксі, бо проспала", "tags": ["втома"] }
```

**GET /api/v1/transactions/?page=1&per_page=20&category=кафе** — список з фільтрами

**POST /api/v1/transactions/parse** — чернетка операції з фрази

```json
{ "text": "вчора таксі 230" }
```

### 📊 Статистика та ліміти

**GET /api/v1/stats/month?month=2026-10** — огляд місяця

**PUT /api/v1/budgets/** — задати ліміти категорій

### 🤖 Асистент

**POST /api/v1/chat/**

```json
{ "message": "Скільки пішло на імпульсивні покупки?" }
```

У відповіді — текст асистента, назва обраного інструмента та знайдені записи.

---

## 🖱️ Інструкція для користувача

1. **Вхід** — зареєструйтеся (email, пароль від 8 символів, ім'я) або увійдіть.
2. **Головна сторінка** — залишок місяця, доходи й витрати порівняно з минулим місяцем, щоденні витрати, структура витрат за категоріями. Стрілками біля назви місяця можна перейти до іншого місяця.
3. **Додавання операції** — кнопка додавання відкриває форму. У поле «Опишіть витрату» можна написати фразу на кшталт «вчора таксі 230» — сума, категорія, дата й нотатка заповняться самі, лишиться перевірити й зберегти.
4. **Транзакції** — список усіх операцій з пошуком, фільтрами за категорією, типом і періодом, сортуванням; операцію можна відкрити, змінити або видалити.
5. **Аналітика** — ключові показники, доходи й витрати за пів року, витрати за категоріями та днями тижня.
6. **Ліміти бюджету** — кнопка «Налаштувати ліміти» задає місячний ліміт для категорії. Якщо витрати досягли 80 % ліміту, після додавання витрати з'явиться попередження.
7. **AI-асистент** — панель «Асистент»: поставте запитання звичайною мовою («скільки я витратила на продукти у вересні?», «що я купувала, коли була втомлена?»). Під відповіддю — записи, на яких вона побудована. «Почати розмову заново» очищає історію.
8. **Профіль** — зміна пароля, вихід на всіх пристроях, видалення акаунта разом з усіма даними.

На телефоні ті самі розділи відкриваються з нижньої панелі навігації.

---

## 📷 Приклади / скриншоти

Усі зображення лежать у теці `screenshots/`.

**Веб-клієнт**

| Головна сторінка | Аналітика |
|---|---|
| ![Головна сторінка](screenshots/web-dashboard.png) | ![Аналітика](screenshots/web-analytics.png) |

| Додавання операції з фрази | AI-асистент |
|---|---|
| ![Додавання операції](screenshots/web-add-transaction.png) | ![Асистент](screenshots/web-assistant.png) |

**Мобільний клієнт (iOS, Expo Go)**

| Головний екран | Операції | Нова витрата | Сповіщення про ліміт |
|---|---|---|---|
| ![Головний екран](screenshots/mobile-home.jpg) | ![Операції](screenshots/mobile-transactions.jpg) | ![Нова витрата](screenshots/mobile-add.jpg) | ![Сповіщення](screenshots/mobile-notification.jpg) |

**Автоматизовані тести**

![Тести](screenshots/tests.png)

---

## 🧪 Проблеми і рішення

| Проблема | Рішення |
|---|---|
| Сервер не стартує: помилка підключення до бази | Запустіть Docker Desktop і `docker compose up -d`; перевірте порт 5433 у `.env` |
| Асистент пише, що він вимкнений | Вкажіть `LLM_API_KEY` у `backend/.env` і перезапустіть сервер |
| Телефон не підключається до сервера | Сервер має працювати з `--host 0.0.0.0`; телефон і комп'ютер — в одній Wi-Fi мережі; відкрийте на телефоні `http://<IP комп'ютера>:8000/health`; перевірте брандмауер |
| Expo Go пише про несумісну версію | Оновіть Expo Go: проєкт на Expo SDK 58 |
| Перший запуск сервера дуже довгий | Один раз завантажується модель ембедингів (~220 МБ), далі старт швидкий |
| «Too many requests» від асистента | Ліміт — 20 запитань за 10 хвилин на користувача; зачекайте |
| Після зміни коду веб-клієнта нічого не змінилось | Перезберіть клієнт: `npm run build` у `frontend/desktop` |

---

## 🧾 Використані джерела / література

- Документація FastAPI — https://fastapi.tiangolo.com/
- Документація React Native — https://reactnative.dev/
- Документація Expo — https://docs.expo.dev/
- PostgreSQL: агрегатні функції — https://www.postgresql.org/docs/current/tutorial-agg.html
- pgvector — https://github.com/pgvector/pgvector
- Groq: виклик інструментів — https://console.groq.com/docs/tool-use
- Модель ембедингів paraphrase-multilingual-MiniLM-L12-v2 — https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Lewis P. et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS, 2020
- Reimers N., Gurevych I. Sentence-BERT. EMNLP, 2019
- OWASP Top 10 for LLM Applications: LLM01 Prompt Injection — https://genai.owasp.org/llmrisk/llm01-prompt-injection/

---

## 📚 Додатково

Детальний опис архітектури, результати оцінювання асистента, приватність, локальна модель (Ollama) і відомі обмеження — у [docs/DETAILS.md](docs/DETAILS.md). Історія комітів оформлена за угодою Conventional Commits (`feat`, `fix`, `docs`, `chore`).
