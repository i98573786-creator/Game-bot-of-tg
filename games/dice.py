from aiogram import Router, types
from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from utils.db import get_or_create_user, change_balance, add_game_history
import random

router = Router()

class DiceCallback(CallbackData, prefix='dice'):
    action: str

@router.callback_query(DiceCallback.filter())
async def on_dice(callback: types.CallbackQuery, callback_data: DiceCallback):
    user = await get_or_create_user(callback.from_user)
    action = callback_data.action
    # support: 100 bets for quick buttons
    bet = 100.0
    if user.balance < bet:
        await callback.answer("Недостатньо коштів", show_alert=True)
        return
    # withdraw
    await change_balance(user.user_id, -bet)
    roll = random.randint(1,6)
    payout = 0.0
    result_text = f"Випало: {roll}."
    if action == 'more':
        if roll > 3:
            payout = bet * 3
    elif action == 'less':
        if roll < 3:
            payout = bet * 3
    elif action == 'even':
        if roll % 2 == 0:
            payout = bet * 2.3
    elif action == 'odd':
        if roll % 2 == 1:
            payout = bet * 2.6

    if payout > 0:
        await change_balance(user.user_id, payout)
        result_text += f" Ви виграли {payout:.2f}!"
        await add_game_history(user.user_id, 'dice', bet, payout, 'win')
    else:
        result_text += " Ви програли."
        await add_game_history(user.user_id, 'dice', bet, 0.0, 'lose')

    await callback.message.answer(result_text)
    await callback.answer()

@router.message()
async def fallback(message: types.Message):
    # ignore
    pass
