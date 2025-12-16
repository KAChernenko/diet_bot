from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from bot.database.db import SessionLocal
from bot.database.models import User, Restrictions, Anthropometry
from bot.diet_engine.menu_generator import generate_weekly_menu
from bot.diet_engine.calories import calculate_macros
from bot.pdf.weekly_pdf import generate_week_pdf

from aiogram.types import FSInputFile

router = Router()


@router.message(Command("menu"))
async def generate_week_menu(message: types.Message, state: FSMContext):

    db = SessionLocal()

    # --------- ЗАГРУЖАЕМ ПОЛЬЗОВАТЕЛЯ ---------
    user = db.query(User).filter(User.tg_id == message.from_user.id).first()
    if not user:
        await message.answer("Профиль не найден. Сначала выполните /start")
        return

    restrictions = db.query(Restrictions).filter(Restrictions.user_id == user.id).first()
    anth = db.query(Anthropometry).filter(Anthropometry.user_id == user.id).first()

    # --------- ПОДГРУЖАЕМ ПРОДУКТЫ ---------
    from bot.database.models import Food
    foods = db.query(Food).all()

    # --------- ФИЛЬТРУЕМ ПО АЛЛЕРГЕНАМ ---------
    allergens = []
    if restrictions and restrictions.allergens:
        import json
        allergens = json.loads(restrictions.allergens)

    from bot.diet_engine.menu_generator import filter_foods
    foods = filter_foods(
        foods,
        allergens=allergens,
        budget=user.budget.lower(),
        max_cook_time=user.cooking_time
    )

    # --------- СЧИТАЕМ НОРМУ КАЛОРИЙ ---------
    from bot.diet_engine.calories import calculate_tdee
    base_kcal = calculate_tdee(user, anth)

    # --------- СЧИТАЕМ РЕКОМЕНДАЦИЮ БЖУ ---------
    macros = calculate_macros(
        user.weight,
        base_kcal,
        anth.somatotype
    )

    # --------- ГЕНЕРИРУЕМ МЕНЮ НА НЕДЕЛЮ ---------
    week_menu = generate_weekly_menu(foods, base_kcal)

    # --------- ГЕНЕРИРУЕМ PDF ---------
    filename = f"week_menu_{message.from_user.id}.pdf"
    generate_week_pdf(week_menu, user, macros, filename)

    # --------- ОТПРАВЛЯЕМ PDF ---------
    pdf = FSInputFile(filename)
    await message.answer_document(pdf, caption="Ваше меню на неделю 📄")

    db.close()
