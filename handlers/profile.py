from aiogram import Router, types
from aiogram.filters import Command
from utils.db import get_user_by_telegram

router = Router()

@router.message(Command("profile"))
async def cmd_profile(message: types.Message):
    user = await get_user_by_telegram(message.from_user.id)
    if not user:
        await message.answer("Ви ще не зареєстровані. Виконайте /start")
        return
    text = (
        f"👤 Профіль\n"
        f"ID: {user.user_id}\n"
        f"Нік: {user.username or '—'}\n"
        f"Баланс: {user.balance:.2f}\n"
        f"Банк: {user.bank_balance:.2f}\n"
        f"Рівень: {user.level}\n"
        f"XP: {user.experience}\n"
        f"VIP: {'Так' if user.vip_status else 'Ні'}\n"
        f"Ігор зіграно: {user.games_played}\n"
        f"Загальний виграш: {user.total_wins:.2f}\n"
    )
    await message.answer(text)
