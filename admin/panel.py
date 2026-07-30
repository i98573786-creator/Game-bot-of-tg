from aiogram import Router, types
from config import settings
from utils.db import get_user_by_telegram, change_balance
from aiogram.filters import Command

router = Router()

@router.message(Command('admin'))
async def admin_panel(message: types.Message):
    if message.from_user.id != settings.OWNER_ID:
        await message.answer('Нема доступу')
        return
    await message.answer('Адмін панель — заготовка. Тут ви зможете керувати економікою, користувачами та робити розсилку.')
