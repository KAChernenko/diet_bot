from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from bot.states import Registration
from bot.keyboards.reply import sex_kb

router = Router()

@router.message(Command("start"))
async def start_cmd(message: types.Message, state: FSMContext):
    await state.set_state(Registration.sex)
    await message.answer(
        "Привет! Давай создадим твой профиль.\nУкажи свой пол:",
        reply_markup=sex_kb()
    )
