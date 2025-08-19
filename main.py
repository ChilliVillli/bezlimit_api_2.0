import asyncio
import os
from aiogram import Dispatcher, Bot
from aiogram.fsm.strategy import FSMStrategy
from dotenv import load_dotenv
from bot import router

load_dotenv()


async def starts():

    bot = Bot(os.getenv('TOKEN'))
    dp = Dispatcher(fsm_strategy=FSMStrategy.USER_IN_CHAT)
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(starts())
    