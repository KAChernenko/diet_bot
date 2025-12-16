from aiogram.fsm.state import StatesGroup, State


class Registration(StatesGroup):
    # Основные данные
    sex = State()
    age = State()
    height = State()
    weight = State()

    # Цель и активность
    goal = State()
    activity = State()
    workouts = State()
    workout_type = State()
    workout_duration = State()

    # Антропометрия
    waist = State()
    neck = State()
    hips = State()

    # Питание
    budget = State()
    cooking_time = State()
    allergens = State()

    # Финальное
    diet_type = State()


class PlanRequest(StatesGroup):
    confirm = State()


class MenuFSM(StatesGroup):
    confirm = State()
