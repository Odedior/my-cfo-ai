from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram import F

router = Router()

users = {}

@router.message(CommandStart())
async def start(message: Message):
    users[message.from_user.id] = {}

    await message.answer(
        "👋 Привет!\n\n"
        "Я My CFO AI — твой личный финансовый директор.\n\n"
        "Как тебя зовут?"
    )


@router.message(F.text)
async def get_name(message: Message):

    user_id = message.from_user.id

    if user_id not in users:
        return

    if "name" not in users[user_id]:
        users[user_id]["name"] = message.text

        await message.answer(
    f"Приятно познакомиться, {message.text}! 👋\n\n"
    "Сколько раз в месяц ты получаешь зарплату?",
    reply_markup=salary_keyboard

        )

        return
from app.keyboards.salary import salary_keyboard
@router.message(F.text == "💰 Один раз")
async def one_salary(message: Message):
    await message.answer(
        "Отлично!\n\n"
        "В какой день месяца приходит зарплата?\n\n"
        "Например:\n"
        "10"
    )


@router.message(F.text == "💵 Два раза")
async def two_salary(message: Message):
    await message.answer(
        "Отлично!\n\n"
        "В какой день приходит первая зарплата?\n\n"
        "Например:\n"
        "10"
    )
    