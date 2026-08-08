"""
Точка входа Telegram-бота записи клиентов.
Инициализация базы данных, бота, планировщика и роутеров.
"""

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode

from config import BOT_TOKEN, validate_config
from database.database import init_db
from scheduler.scheduler import setup_scheduler
from handlers import (
    start,
    clients,
    appointments,
    calendar_handler,
    settings,
)

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("bot.log", encoding="utf-8"),
    ],
)

logger = logging.getLogger(__name__)


async def main() -> None:
    """Запуск приложения."""
    logger.info("Запуск Telegram-бота записи клиентов...")

    # 1. Валидация конфигурации
    validate_config()

    # 2. Инициализация базы данных
    await init_db()

    # 3. Инициализация бота и диспетчера
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # 4. Регистрация роутеров
    dp.include_router(start.router)
    dp.include_router(clients.router)
    dp.include_router(appointments.router)
    dp.include_router(calendar_handler.router)
    dp.include_router(settings.router)

    # 5. Запуск планировщика напоминаний
    scheduler = setup_scheduler(bot)
    scheduler.start()

    logger.info("Бот готов к работе. Начинаем polling.")

    try:
        # Пропускаем накопившиеся апдейты
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        logger.info("Остановка планировщика и завершение сессии бота...")
        scheduler.shutdown()
        await bot.session.close()
        logger.info("Бот успешно остановлен.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Бот остановлен пользователем.")
