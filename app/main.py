from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
import asyncio
import os

from app.handlers.start import router as start_router
from app.core.database import init_db

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

dp.include_router(start_router)


async def main():
    await init_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    
