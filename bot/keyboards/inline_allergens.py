from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

ALLERGENS = [
    ("Орехи", "nuts"),
    ("Молоко", "milk"),
    ("Глютен", "gluten"),
    ("Яйца", "eggs"),
    ("Рыба", "fish"),
    ("Морепродукты", "seafood")
]


def allergens_kb(selected=None):
    if selected is None:
        selected = []

    keyboard = []

    for title, key in ALLERGENS:
        mark = "✅" if key in selected else ""
        keyboard.append([
            InlineKeyboardButton(
                text=f"{title} {mark}",
                callback_data=f"allergen:{key}"
            )
        ])

    keyboard.append([
        InlineKeyboardButton(text="Готово", callback_data="allergen_done")
    ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
