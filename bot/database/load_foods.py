import json
from bot.database.db import SessionLocal
from bot.database.models import Food

def load_foods():
    db = SessionLocal()

    with open("bot/data/foods.json", "r", encoding="utf-8") as f:
        foods = json.load(f)

    # очистка таблицы
    db.query(Food).delete()

    for item in foods:
        food = Food(
            name=item["name"],
            kcal=item["kcal"],
            protein=item["protein"],
            fat=item["fat"],
            carbs=item["carbs"],
            category=item["category"],
            allergens=json.dumps(item.get("allergens", []), ensure_ascii=False),
            cooking_time=item.get("cooking_time", 0),
            cost_level=item.get("cost_level", "medium")
        )
        db.add(food)

    db.commit()
    db.close()

if __name__ == "__main__":
    load_foods()
    print("Foods loaded successfully.")
