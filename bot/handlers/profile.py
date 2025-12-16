from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, ReplyKeyboardRemove

from bot.states import Registration
from bot.keyboards.reply import (
    sex_kb, goal_kb, activity_kb, workout_type_kb,
    budget_kb, diet_type_kb
)
from bot.keyboards.inline_allergens import allergens_kb

from bot.database.db import SessionLocal
from bot.database.models import User, Restrictions, Anthropometry
from bot.diet_engine.anthropometry import calculate_body_fat, determine_somatotype

import json

router = Router()


SEX_MAP = {
    "мужчина": "male",
    "женщина": "female",
}

GOAL_MAP = {
    "похудение": "lose",
    "поддержание": "maintain",
    "набор массы": "gain",
}

ACTIVITY_MAP = {
    "низкая": "low",
    "средняя": "medium",
    "высокая": "high",
}

WORKOUT_TYPE_MAP = {
    "силовые": "strength",
    "кардио": "cardio",
    "смешанные": "mixed",
}

BUDGET_MAP = {
    "низкий": "low",
    "средний": "medium",
    "высокий": "high",
}

DIET_TYPE_MAP = {
    "обычное": "normal",
    "вегетарианское": "vegetarian",
    "веганское": "vegan",
}

# ---------------------------------------------------------
# /start
# ---------------------------------------------------------

@router.message(Command("start"))
async def start_cmd(message: types.Message, state: FSMContext):
    await state.clear()
    await state.set_state(Registration.sex)
    await message.answer(
        "Привет 👋\nДавай создадим твой профиль.\n\nУкажи свой пол:",
        reply_markup=sex_kb()
    )

# ---------------------------------------------------------
# ОСНОВНЫЕ ПАРАМЕТРЫ
# ---------------------------------------------------------

@router.message(Registration.sex)
async def reg_sex(message: types.Message, state: FSMContext):
    text = message.text.lower()
    if text not in SEX_MAP:
        return await message.answer("Пожалуйста, выбери пол с клавиатуры.")

    await state.update_data(sex=SEX_MAP[text])
    await state.set_state(Registration.age)
    await message.answer("Укажи свой возраст:", reply_markup=ReplyKeyboardRemove())

@router.message(Registration.age)
async def reg_age(message: types.Message, state: FSMContext):
    try:
        age = int(message.text)
    except:
        return await message.answer("Возраст должен быть числом.")
    await state.update_data(age=age)

    await state.set_state(Registration.height)
    await message.answer("Рост в сантиметрах?")

@router.message(Registration.height)
async def reg_height(message: types.Message, state: FSMContext):
    try:
        height = float(message.text)
    except:
        return await message.answer("Введите число.")
    await state.update_data(height=height)

    await state.set_state(Registration.weight)
    await message.answer("Вес в килограммах?")

@router.message(Registration.weight)
async def reg_weight(message: types.Message, state: FSMContext):
    try:
        weight = float(message.text)
    except:
        return await message.answer("Введите число.")
    await state.update_data(weight=weight)

    await state.set_state(Registration.goal)
    await message.answer("Какая у тебя цель?", reply_markup=goal_kb())

# ---------------------------------------------------------
# ФИЗИЧЕСКАЯ АКТИВНОСТЬ
# ---------------------------------------------------------

@router.message(Registration.goal)
async def reg_goal(message: types.Message, state: FSMContext):
    text = message.text.lower()
    if text not in GOAL_MAP:
        return await message.answer("Выберите цель кнопкой.")
    await state.update_data(goal=GOAL_MAP[text])

    await state.set_state(Registration.activity)
    await message.answer("Какой уровень активности?", reply_markup=activity_kb())

@router.message(Registration.activity)
async def reg_activity(message: types.Message, state: FSMContext):
    text = message.text.lower()
    if text not in ACTIVITY_MAP:
        return await message.answer("Используй кнопки ниже.")
    await state.update_data(activity=ACTIVITY_MAP[text])

    await state.set_state(Registration.workouts)
    await message.answer("Сколько тренировок в неделю?", reply_markup=ReplyKeyboardRemove())

@router.message(Registration.workouts)
async def reg_workouts(message: types.Message, state: FSMContext):
    try:
        w = int(message.text)
    except:
        return await message.answer("Введите число.")
    await state.update_data(workouts=w)

    await state.set_state(Registration.workout_type)
    await message.answer("Выбери тип тренировок:", reply_markup=workout_type_kb())

@router.message(Registration.workout_type)
async def reg_workout_type(message: types.Message, state: FSMContext):
    text = message.text.lower()
    if text not in WORKOUT_TYPE_MAP:
        return await message.answer("Выбери тип тренировки кнопкой.")
    await state.update_data(workout_type=WORKOUT_TYPE_MAP[text])

    await state.set_state(Registration.workout_duration)
    await message.answer("Средняя длительность тренировки (в минутах)?", reply_markup=ReplyKeyboardRemove())

@router.message(Registration.workout_duration)
async def reg_workout_duration(message: types.Message, state: FSMContext):
    try:
        d = int(message.text)
    except:
        return await message.answer("Введите число.")
    await state.update_data(workout_duration=d)

    await state.set_state(Registration.waist)
    await message.answer("Окружность талии (см)?")

# ---------------------------------------------------------
# АНТРОПОМЕТРИЯ
# ---------------------------------------------------------

@router.message(Registration.waist)
async def reg_waist(message: types.Message, state: FSMContext):
    await state.update_data(waist=float(message.text))
    await state.set_state(Registration.neck)
    await message.answer("Окружность шеи (см)?")

@router.message(Registration.neck)
async def reg_neck(message: types.Message, state: FSMContext):
    await state.update_data(neck=float(message.text))
    await state.set_state(Registration.hips)
    await message.answer("Окружность бёдер (если мужчина — введи 0):")

@router.message(Registration.hips)
async def reg_hips(message: types.Message, state: FSMContext):
    await state.update_data(hips=float(message.text))

    await state.set_state(Registration.budget)
    await message.answer("Бюджет питания:", reply_markup=budget_kb())

# ---------------------------------------------------------
# ПИТАНИЕ
# ---------------------------------------------------------

@router.message(Registration.budget)
async def reg_budget(message: types.Message, state: FSMContext):
    text = message.text.lower()
    if text not in BUDGET_MAP:
        return await message.answer("Выберите бюджет кнопкой.")

    await state.update_data(budget=BUDGET_MAP[text])

    await state.set_state(Registration.cooking_time)
    await message.answer("Максимальное время готовки (мин)?", reply_markup=ReplyKeyboardRemove())

@router.message(Registration.cooking_time)
async def reg_cook_time(message: types.Message, state: FSMContext):
    await state.update_data(cooking_time=int(message.text))
    await state.update_data(allergens=[])
    await state.set_state(Registration.allergens)

    await message.answer("Выбери аллергены (можно несколько):", reply_markup=allergens_kb([]))

# ---------------------------------------------------------
# INLINE АЛЛЕРГЕНЫ
# ---------------------------------------------------------

@router.callback_query(Registration.allergens, lambda c: c.data.startswith("allergen:"))
async def add_allergen(callback: CallbackQuery, state: FSMContext):
    allergen = callback.data.split(":")[1]
    data = await state.get_data()
    selected = data.get("allergens", [])

    if allergen in selected:
        selected.remove(allergen)
    else:
        selected.append(allergen)

    await state.update_data(allergens=selected)

    await callback.message.edit_reply_markup(reply_markup=allergens_kb(selected))
    await callback.answer()

@router.callback_query(Registration.allergens, lambda c: c.data == "allergen_done")
async def finish_allergens(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.answer("Готово!")

    await state.set_state(Registration.diet_type)
    await callback.message.answer("Выбери тип питания:", reply_markup=diet_type_kb())

# ---------------------------------------------------------
# ФИНААААЛ — СОХРАНЕНИЕ
# ---------------------------------------------------------

@router.message(Registration.diet_type)
async def reg_finish(message: types.Message, state: FSMContext):
    text = message.text.lower()
    if text not in DIET_TYPE_MAP:
        return await message.answer("Выбери тип питания кнопкой.")

    await state.update_data(diet_type=DIET_TYPE_MAP[text])
    data = await state.get_data()

    db = SessionLocal()

    old = db.query(User).filter(User.tg_id == message.from_user.id).first()
    if old:
        db.delete(old)
        db.commit()

    user = User(
        tg_id=message.from_user.id,
        sex=data["sex"],
        age=data["age"],
        height=data["height"],
        weight=data["weight"],
        goal=data["goal"],
        activity=data["activity"],
        workouts_per_week=data["workouts"],
        workout_type=data["workout_type"],
        workout_duration=data["workout_duration"],
        budget=data["budget"],
        cooking_time=data["cooking_time"]
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    bf = calculate_body_fat(
        sex=data["sex"],
        waist=data["waist"],
        neck=data["neck"],
        height=data["height"],
        hips=data["hips"]
    )
    som = determine_somatotype(bf)

    anth = Anthropometry(
        user_id=user.id,
        waist=data["waist"],
        neck=data["neck"],
        hips=data["hips"],
        body_fat=bf,
        somatotype=som
    )
    db.add(anth)

    rest = Restrictions(
        user_id=user.id,
        allergens=json.dumps(data["allergens"]),
        disliked=json.dumps([]),
        diet_type=data["diet_type"]
    )
    db.add(rest)

    db.commit()
    db.close()

    await state.clear()
    await message.answer("🎉 Профиль сохранён! Теперь можешь вызвать /menu")

