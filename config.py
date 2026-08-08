"""
Конфигурация приложения.
Загружает переменные из .env и предоставляет типизированные константы.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Загружаем .env из корня проекта
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# ──────────────────────────────────────────────
# Telegram
# ──────────────────────────────────────────────
BOT_TOKEN: str = os.getenv("BOT_TOKEN", "").strip().strip("'\"")
admin_id_raw: str = os.getenv("ADMIN_ID", "").strip().strip("'\"")
ADMIN_ID: int = int(admin_id_raw) if admin_id_raw.isdigit() else 0

# ──────────────────────────────────────────────
# Google OAuth 2.0
# ──────────────────────────────────────────────
GOOGLE_CLIENT_ID: str = os.getenv("GOOGLE_CLIENT_ID", "").strip().strip("'\"")
GOOGLE_CLIENT_SECRET: str = os.getenv("GOOGLE_CLIENT_SECRET", "").strip().strip("'\"")
GOOGLE_SCOPES: list[str] = ["https://www.googleapis.com/auth/calendar"]

# ──────────────────────────────────────────────
# Часовой пояс
# ──────────────────────────────────────────────
TIMEZONE: str = os.getenv("TIMEZONE", "Europe/Amsterdam")

# ──────────────────────────────────────────────
# База данных
# ──────────────────────────────────────────────
DATABASE_PATH: str = str(BASE_DIR / "bot.db")

# ──────────────────────────────────────────────
# Услуги (захардкожены для MVP)
# ──────────────────────────────────────────────
SERVICES: list[str] = [
    "Консультация",
    "Процедура",
    "Встреча",
    "Другое",
]

# ──────────────────────────────────────────────
# Валидация обязательных переменных
# ──────────────────────────────────────────────
def validate_config() -> None:
    """Проверяет наличие критически важных переменных."""
    errors: list[str] = []
    if not BOT_TOKEN:
        errors.append("BOT_TOKEN не задан в .env")
    if ADMIN_ID == 0:
        errors.append("ADMIN_ID не задан в .env")
    if errors:
        for err in errors:
            print(f"❌ {err}", file=sys.stderr)
        sys.exit(1)
