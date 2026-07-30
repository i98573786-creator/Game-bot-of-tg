from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters.callback_data import callback_data

from aiogram.filters.callback_data import CallbackData

class DiceCallback(CallbackData, prefix='dice'):
    action: str

def dice_100_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='Кубик 100 б (Більше 3)', callback_data=DiceCallback(action='more').pack())],
        [InlineKeyboardButton(text='Кубик 100 м (Менше 3)', callback_data=DiceCallback(action='less').pack())],
        [InlineKeyboardButton(text='Кубик 100 п (Парне)', callback_data=DiceCallback(action='even').pack())],
        [InlineKeyboardButton(text='Кубик 100 н (Непарне)', callback_data=DiceCallback(action='odd').pack())],
    ])
    return kb
