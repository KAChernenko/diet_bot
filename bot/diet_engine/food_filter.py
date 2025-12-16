def filter_foods(foods, restrictions, budget=None, cooking_time=None):
    allergens = restrictions.allergens if restrictions else []
    disliked = restrictions.disliked if restrictions else []
    diet_type = restrictions.diet_type if restrictions else None

    result = []
    for food in foods:

        if allergens and any(a in food["allergens"] for a in allergens):
            continue

        if disliked and any(d.lower() in food["name"].lower() for d in disliked):
            continue

        if budget and food["cost_level"] != budget:
            continue

        if cooking_time and food["cooking_time"] > cooking_time:
            continue

        if diet_type == "vegan":
            if food["category"] in ["мясо", "рыба", "яйца", "молочка"]:
                continue

        elif diet_type == "keto":
            if food["carbs"] > 10:
                continue

        result.append(food)

    return result
