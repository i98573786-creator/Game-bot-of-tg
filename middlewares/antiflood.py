from aiogram import BaseMiddleware, types
from aiogram.types import Message
import time

class AntiFloodMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        # простий приклад — можна розширити
        return await handler(event, data)
