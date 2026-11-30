import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "9019875929:AAF_LimW4AyjpfMXLg1Ocw_dtXDcm4xjKm0"
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer("Assalomu alaykum! Toshloq botiga xush kelibsiz! 🕌\n\n/start - boshlash\n/help - yordam")

@dp.message(Command("help"))
async def help_cmd(msg: types.Message):
    await msg.answer("Savollaringiz bo'lsa yozing!")

@dp.message()
async def echo(msg: types.Message):
    await msg.answer(f"Siz yozdingiz: {msg.text}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
