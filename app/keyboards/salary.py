from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


salary_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="💰 Один раз"),
            KeyboardButton(text="💵 Два раза"),
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
)


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="💸 Расход"),
            KeyboardButton(text="💰 Доход"),
        ],
        [
            KeyboardButton(text="📊 Финансы"),
            KeyboardButton(text="🤖 AI-директор"),
        ],
        [
            KeyboardButton(text="⚙️ Профиль"),
        ]
    ],
    resize_keyboard=True,
)
