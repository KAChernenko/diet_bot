import random

# ---------------- КАЛОРИЙНОЕ РАСПРЕДЕЛЕНИЕ ----------------

MEAL_SPLIT = {
    "breakfast": 0.25,
    "lunch": 0.35,
    "dinner": 0.30,
    "snack": 0.10
}

# ---------------- ПОРЦИОННЫЕ ОГРАНИЧЕНИЯ ----------------

PORTION_LIMITS = {
    "protein": (80, 250),
    "side": (80, 250),
    "vegetables": (80, 200),
    "breakfast": (120, 250),
    "fruits": (100, 200),
    "snacks": (15, 40)
}

def clamp(category, value):
    low, high = PORTION_LIMITS.get(category, (50, 300))
    return max(low, min(high, value))

# ---------------- УТИЛИТЫ ----------------

def pick(foods, category):
    items = [f for f in foods if f.category == category]
    return random.choice(items) if items else None

def portion_for_kcal(food, target_kcal, category):
    if food.kcal <= 0:
        return 100, 0
    portion = 100 * (target_kcal / food.kcal)
    portion = clamp(category, portion)
    kcal = food.kcal * portion / 100
    return round(portion), round(kcal)

# ---------------- БАЗОВЫЕ ПРИЁМЫ ПИЩИ ----------------

def base_breakfast(foods, kcal):
    carb = pick(foods, "breakfast")
    protein = pick(foods, "protein")

    result = []
    for item in [carb, protein]:
        portion, kc = portion_for_kcal(item, kcal / 2, item.category)
        result.append({"name": item.name, "portion": portion, "kcal": kc, "cat": item.category})
    return result

def base_lunch(foods, kcal):
    protein = pick(foods, "protein")
    side = pick(foods, "side")
    veg = pick(foods, "vegetables")

    result = []
    for item in [protein, side, veg]:
        portion, kc = portion_for_kcal(item, kcal / 3, item.category)
        result.append({"name": item.name, "portion": portion, "kcal": kc, "cat": item.category})
    return result

def base_dinner(foods, kcal):
    protein = pick(foods, "protein")
    veg = pick(foods, "vegetables")

    result = []
    for item in [protein, veg]:
        portion, kc = portion_for_kcal(item, kcal / 2, item.category)
        result.append({"name": item.name, "portion": portion, "kcal": kc, "cat": item.category})
    return result

def base_snack(foods, kcal):
    snack = pick(foods, "snacks") or pick(foods, "fruits")
    portion, kc = portion_for_kcal(snack, kcal, snack.category)
    return [{"name": snack.name, "portion": portion, "kcal": kc, "cat": snack.category}]

# ---------------- ДОБИВАНИЕ КАЛОРИЙ ----------------

def add_extra_food(foods, menu, missing_kcal):
    """
    Добавляет дополнительные продукты, пока калорийность не будет покрыта.
    """
    PRIORITY = ["side", "protein", "fruits", "snacks"]

    for cat in PRIORITY:
        food = pick(foods, cat)
        if not food:
            continue

        portion, kc = portion_for_kcal(food, missing_kcal, cat)

        if kc < 30:  # чтобы не добавлять смехотворные 10-20 ккал
            continue

        menu.append({
            "name": food.name,
            "portion": portion,
            "kcal": kc,
            "cat": cat
        })

        return kc

    return 0

# ---------------- ГЕНЕРАЦИЯ ДНЯ ----------------

def generate_daily_menu(foods, target_kcal):

    meals = {
        "breakfast": base_breakfast(foods, target_kcal * MEAL_SPLIT["breakfast"]),
        "lunch": base_lunch(foods, target_kcal * MEAL_SPLIT["lunch"]),
        "dinner": base_dinner(foods, target_kcal * MEAL_SPLIT["dinner"]),
        "snack": base_snack(foods, target_kcal * MEAL_SPLIT["snack"]),
    }

    # ----- считаем калории -----
    total = sum(item["kcal"] for meal in meals.values() for item in meal)

    # ----- добиваем если не хватает -----
    attempt = 0
    while total < target_kcal * 0.95 and attempt < 12:
        add_kcal = add_extra_food(foods, meals["lunch"], target_kcal - total)
        if add_kcal == 0:
            break
        total += add_kcal
        attempt += 1

    day = meals.copy()
    day["total_kcal"] = round(total)
    day["target_kcal"] = round(target_kcal)

    return day

def filter_foods(all_foods, allergens, budget, max_cook_time):
    """
    Фильтруем продукты по:
    - аллергенам
    - бюджету
    - времени приготовления
    """

    result = []

    for f in all_foods:

        # игнорируем масла/соусы
        if f.category == "condiments":
            continue

        # аллергены
        if any(a in f.allergens for a in allergens):
            continue

        # бюджет — если низкий, убираем дорогие
        if budget in ("low", "низкий") and f.cost_level == "high":
            continue

        # время готовки
        if f.cooking_time and f.cooking_time > max_cook_time:
            continue

        result.append(f)

    return result

# ---------------- НЕДЕЛЯ ----------------

def generate_weekly_menu(foods, target_kcal):
    return {day: generate_daily_menu(foods, target_kcal) for day in range(1, 8)}
