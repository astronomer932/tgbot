import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8880976783:AAEExjwyqZ7"
CHANNELS = [
    "@+XI_Gg13RfsZkNGQ0",
    "@+U-4vs4oxBT5lZjEy",
    "@+o_JJaROOPR9jMGYO"
]

bot = Bot(token=TOKEN)
dp = Dispatcher()

def is_subscribed(user_id, channel):
    try:
        member = bot.get_chat_member(chat_id=channel, user_id=user_id)
        return member.status not in ("left", "kicked")
    except:
        return False

@dp.message(Command("start"))
async def start(message: types.Message):
    user_id = message.from_user.id
    subscribed = all(is_subscribed(user_id, ch) for ch in CHANNELS)
    if subscribed:
        await message.answer("✅ Доступ открыт")
    else:
        await message.answer("❌ Подпишись на каналы:\n1. t.me/+XI_Gg13RfsZkNGQ0\n2. t.me/+U-4vs4oxBT5lZjEy\n3. t.me/+o_JJaROOPR9jMGYO")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())