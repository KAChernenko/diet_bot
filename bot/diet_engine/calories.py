# bot/diet_engine/calories.py

# ----------------------------------------------
# 1. Базовый метаболизм — формула Mifflin-St Jeor
# ----------------------------------------------

def calculate_bmr(user):
    """
    BMR по формуле Миффлина — Сан Жеора
    """
    sex = user.sex.lower()

    if sex in ("male", "мужчина"):
        return 10 * user.weight + 6.25 * user.height - 5 * user.age + 5
    else:
        return 10 * user.weight + 6.25 * user.height - 5 * user.age - 161


# ----------------------------------------------
# 2. Коэффициенты активности
# ----------------------------------------------

def activity_factor(level: str) -> float:
    level = level.lower()

    mapping = {
        "низкая": 1.2,
        "low": 1.2,

        "средняя": 1.375,
        "medium": 1.375,

        "высокая": 1.55,
        "high": 1.55,
    }

    return mapping.get(level, 1.2)


# ----------------------------------------------
# 3. Цель: похудение / набор
# ----------------------------------------------

def apply_goal(tdee, goal: str):
    goal = goal.lower()

    if goal in ("похудение", "lose"):
        return tdee * 0.85

    if goal in ("набор массы", "gain"):
        return tdee * 1.15

    return tdee  # поддержание


# ----------------------------------------------
# 4. Итоговая функция TDEE
# ----------------------------------------------

def calculate_tdee(user, anth=None):
    """
    Высчитывает итоговую норму калорий
    """
    bmr = calculate_bmr(user)
    tdee = bmr * activity_factor(user.activity)

    # учёт цели
    tdee = apply_goal(tdee, user.goal)

    # можно добавлять поправки по соматотипу, если нужно
    return round(tdee, 1)


# ----------------------------------------------
# 5. Расчёт БЖУ по соматотипу
# ----------------------------------------------

def calculate_macros(weight, kcal, somatotype: str):
    """
    Возвращает словарь:
    protein, fat, carbs — в граммах
    """

    somatotype = somatotype.lower()

    if somatotype.startswith("эктоморф"):
        carbs_ratio = 0.55
        protein_ratio = 0.25
        fat_ratio = 0.20

    elif somatotype.startswith("эндоморф"):
        carbs_ratio = 0.35
        protein_ratio = 0.40
        fat_ratio = 0.25

    else:  # мезоморф
        carbs_ratio = 0.45
        protein_ratio = 0.30
        fat_ratio = 0.25

    protein_kcal = kcal * protein_ratio
    fat_kcal = kcal * fat_ratio
    carbs_kcal = kcal * carbs_ratio

    return {
        "protein": round(protein_kcal / 4, 1),
        "fat": round(fat_kcal / 9, 1),
        "carbs": round(carbs_kcal / 4, 1),
    }
