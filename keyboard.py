from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Приступить к поиску!')
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

categorys = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Бриллиант'),
            KeyboardButton(text='Платина'),
            KeyboardButton(text='Золото')
        ],
        [
            KeyboardButton(text='Серебро'),
            KeyboardButton(text='Бронза')
        ],
        [
            KeyboardButton(text='Пропустить')
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

price = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='450'),
            KeyboardButton(text='650'),
            KeyboardButton(text='850'),
            KeyboardButton(text='1100'),
        ],
        [
            KeyboardButton(text='1400'),
            KeyboardButton(text='1700'),
            KeyboardButton(text='2200'),
        ],
        [
            KeyboardButton(text='2700'),
            KeyboardButton(text='3200'),
            KeyboardButton(text='4200'),
        ],
        [
            KeyboardButton(text='3200,4200'),
        ],
        [
            KeyboardButton(text='Пропустить')
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

maska = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Ввести маску')
        ]
    ],
    resize_keyboard=True
)

next_step = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Пропустить')
        ]
    ],
    resize_keyboard=True
)


cancel = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='отмена поиска')
        ]
    ],
    resize_keyboard=True
)