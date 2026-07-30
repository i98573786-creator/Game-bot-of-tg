from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from keyboards.dice_kb import dice_100_kb

def main_menu_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='👤 Профіль', callback_data='menu:profile')],
        [InlineKeyboardButton(text='🎲 Ігри', callback_data='menu:games')],
        [InlineKeyboardButton(text='💰 Баланс', callback_data='menu:balance')],
        [InlineKeyboardButton(text='🏦 Банк', callback_data='menu:bank')],
        [InlineKeyboardButton(text='🎁 Бонус', callback_data='menu:bonus')],
        [InlineKeyboardButton(text='🏆 Топ', callback_data='menu:top')],
        [InlineKeyboardButton(text='👥 Реферали', callback_data='menu:refs')],
    ])
    return kb
