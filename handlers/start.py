from aiogram import Router, types
from aiogram.filters import Command
from keyboards.common import main_menu_kb
from utils.db import get_or_create_user

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    user = await get_or_create_user(message.from_user)
    text = (
        f"👋 Вітаю, {message.from_user.full_name}!\n"
        "Це Casino Bot — бот з іграми та економікою.\n"
        "Використайте меню нижче для початку."
    )
    await message.answer(text, reply_markup=main_menu_kb())
