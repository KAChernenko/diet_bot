from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


# ---------------------------------------------------------
# Пол
# ---------------------------------------------------------

def sex_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Мужчина")],
            [KeyboardButton(text="Женщина")]
        ],
        resize_keyboard=True
    )


# ---------------------------------------------------------
# Цель
# ---------------------------------------------------------

def goal_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Похудение")],
            [KeyboardButton(text="Поддержание")],
            [KeyboardButton(text="Набор массы")]
        ],
        resize_keyboard=True
    )


# ---------------------------------------------------------
# Уровень активности
# ---------------------------------------------------------

def activity_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Низкая")],
            [KeyboardButton(text="Средняя")],
            [KeyboardButton(text="Высокая")]
        ],
        resize_keyboard=True
    )


# ---------------------------------------------------------
# Тип тренировок
# ---------------------------------------------------------

def workout_type_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Силовые")],
            [KeyboardButton(text="Кардио")],
            [KeyboardButton(text="Смешанные")],
        ],
        resize_keyboard=True
    )


# ---------------------------------------------------------
# Бюджет
# ---------------------------------------------------------

def budget_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Низкий")],
            [KeyboardButton(text="Средний")],
            [KeyboardButton(text="Высокий")],
        ],
        resize_keyboard=True
    )


# ---------------------------------------------------------
# Тип питания
# ---------------------------------------------------------

def diet_type_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Обычное")],
            [KeyboardButton(text="Вегетарианское")],
            [KeyboardButton(text="Веганское")],
        ],
        resize_keyboard=True
    )
