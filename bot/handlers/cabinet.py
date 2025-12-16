from aiogram import Router, types
from aiogram.filters import Command
from bot.database.db import SessionLocal
from bot.database.models import User, Restrictions, Anthropometry

router = Router()


@router.message(Command("cabinet"))
async def cabinet(message: types.Message):
    db = SessionLocal()

    user = db.query(User).filter(User.tg_id == message.from_user.id).first()

    if not user:
        await message.answer("Ты ещё не зарегистрирован. Используй команду /start")
        return

    restrictions = db.query(Restrictions).filter(Restrictions.user_id == user.id).first()
    anth = db.query(Anthropometry).filter(Anthropometry.user_id == user.id).first()

    text = (
        f"<b>Профиль пользователя</b>\n\n"
        f"Пол: {user.sex}\n"
        f"Возраст: {user.age}\n"
        f"Рост: {user.height} см\n"
        f"Вес: {user.weight} кг\n"
        f"Цель: {user.goal}\n"
        f"Активность: {user.activity}\n"
        f"Тренировок/неделю: {user.workouts_per_week}\n"
        f"Тип тренировок: {user.workout_type}\n"
        f"Длительность: {user.workout_duration} мин\n"
        f"\n"
        f"<b>Антропометрия</b>\n"
        f"Талия: {anth.waist} см\n"
        f"Шея: {anth.neck} см\n"
        f"Бёдра: {anth.hips} см\n"
        f"Процент жира: {anth.body_fat}%\n"
        f"Соматотип: {anth.somatotype}\n"
        f"\n"
        f"<b>Питание</b>\n"
        f"Бюджет: {user.budget}\n"
        f"Время готовки: {user.cooking_time} мин\n"
        f"Тип диеты: {restrictions.diet_type}\n"
    )

    await message.answer(text)
    db.close()
