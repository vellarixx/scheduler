# Telegram-бот записи клиентов (MVP)

Автоматизация записи клиентов с поддержкой SQLite, Google Calendar API (OAuth 2.0) и автоматической отправкой напоминаний (APScheduler).

---

## 🛠 Технологический стек

* **Python**: 3.12+
* **Framework**: aiogram 3.x
* **БД**: SQLite + `aiosqlite`
* **Календарь**: Google Calendar API v3 + OAuth 2.0
* **Планировщик**: APScheduler
* **Часовой пояс**: `Europe/Amsterdam` (конфигурируемый)

---

## 📁 Структура проекта

```
bot/
├── main.py                  # Точка входа: бот + планировщик
├── config.py                # Загрузка .env и настройки
├── database/
│   ├── database.py          # Подключение и DDL SQLite
│   ├── models.py            # Dataclass-модели
│   └── queries.py           # CRUD-операции (async)
├── handlers/
│   ├── start.py             # /start, /help, /cancel, главное меню
│   ├── clients.py           # Добавление, просмотр, поиск, редактирование клиентов
│   ├── appointments.py      # Создание, просмотр, перенос, отмена, завершение записей
│   ├── calendar_handler.py  # Авторизация Google OAuth
│   └── settings.py          # Просмотр системных настроек
├── keyboards/
│   ├── main_kb.py           # Главное меню
│   ├── clients_kb.py        # Клавиатуры клиентов
│   └── appointments_kb.py   # Клавиатуры записей
├── services/
│   ├── google_calendar.py   # Google Calendar API (OAuth, CRUD событий)
│   ├── appointments.py      # Оркестрация записей и проверок
│   └── reminders.py         # Логика отправки напоминаний (24ч и 2ч)
├── scheduler/
│   └── scheduler.py         # APScheduler (проверка каждые 60 секунд)
├── utils/
│   ├── dates.py             # Форматирование и timezone-утилиты
│   └── validators.py        # Валидация телефонов, дат, времени, длительности
├── states/
│   ├── client_states.py     # FSM-состояния клиентов
│   └── appointment_states.py# FSM-состояния записей
├── .env                     # Секретные переменные (НЕ для Git)
├── requirements.txt         # Зависимости проекта
└── bot.db                   # SQLite база данных (создаётся автоматически)
```

---

## ⚙️ Быстрый запуск

### 1. Установка зависимостей

```bash
cd bot
python -m venv .venv
# Активация venv:
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Настройка `.env`

Создайте или отредактируйте файл `.env`:

```env
BOT_TOKEN=your_telegram_bot_token_here
ADMIN_ID=123456789

GOOGLE_CLIENT_ID=your_google_client_id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your_google_client_secret

TIMEZONE=Europe/Amsterdam
```

* **BOT_TOKEN**: Получите у [@BotFather](https://t.me/BotFather) в Telegram.
* **ADMIN_ID**: Ваш numeric Telegram ID (можно узнать у [@userinfobot](https://t.me/userinfobot)).
* **GOOGLE_CLIENT_ID** и **GOOGLE_CLIENT_SECRET**: Создайте проект в [Google Cloud Console](https://console.cloud.google.com/), включите Google Calendar API и создайте **OAuth 2.0 Client ID** (Тип: Desktop App / Desktop).

### 3. Запуск бота

```bash
python main.py
```

---

## 🚀 Сценарий использования (Критерии приёмки)

1. **Запуск**: Отправьте `/start` в боте с аккаунта `ADMIN_ID`. Появится главное меню.
2. **Google Calendar**: Перейдите в `📆 Календарь` -> `🔗 Подключить Google Calendar`, авторизуйтесь по ссылке и отправьте полученный код боту.
3. **Добавление клиента**: Нажмите `➕ Добавить клиента` -> Введите имя, телефон, Telegram ID (опционально), комментарий.
4. **Создание записи**: Нажмите `📅 Записать клиента` -> Выберите клиента -> Услугу -> Дату (ДД.ММ.ГГГГ) -> Время (ЧЧ:ММ) -> Длительность (мин) -> Подтвердите.
   * Бот создаст запись в SQLite и событие в Google Calendar.
   * Бот отправит подтверждение клиенту (если указан Telegram ID).
5. **Проверка пересечений**: Попробуйте создать запись на перекрывающийся интервал времени — бот вернёт ошибку с деталями существующей записи.
6. **Напоминания**: Каждую минуту APScheduler проверяет предстоящие записи и отправляет уведомление за 24 часа и за 2 часа до начала.
7. **Перенос и отмена**: В разделе `📋 Записи` выберите запись. Нажмите `✏️ Перенести` или `❌ Отменить` — изменения мгновенно применятся в SQLite и Google Calendar.
