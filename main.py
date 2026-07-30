"""Casino Bot

Простий скелет проєкту для Telegram-бота казино з використанням aiogram 3.x
"""

from config import settings
from utils.logger import setup_logging
from database.init_db import init_db
from aiogram import Bot, Dispatcher
import asyncio

from handlers.start import router as start_router
from handlers.profile import router as profile_router
from games.dice import router as dice_router

async def main():
    setup_logging()
    await init_db()

    bot = Bot(token=settings.BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(profile_router)
    dp.include_router(dice_router)

    print("Bot is starting...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == '__main__':
    asyncio.run(main())
