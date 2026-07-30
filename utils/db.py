from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from database import models
from database import Base
from database import engine
from database import AsyncSessionLocal

from aiogram.types import User as TgUser

async def get_or_create_user(tg_user: TgUser):
    async with AsyncSessionLocal() as session:
        q = select(models.User).where(models.User.user_id == tg_user.id)
        res = await session.execute(q)
        user = res.scalar_one_or_none()
        if user:
            return user
        user = models.User(
            user_id=tg_user.id,
            username=tg_user.username,
            first_name=tg_user.first_name,
            balance=1000.0  # стартовий баланс
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user

async def get_user_by_telegram(telegram_id: int):
    async with AsyncSessionLocal() as session:
        q = select(models.User).where(models.User.user_id == telegram_id)
        res = await session.execute(q)
        return res.scalar_one_or_none()

async def change_balance(user_id: int, amount: float):
    async with AsyncSessionLocal() as session:
        q = select(models.User).where(models.User.user_id == user_id)
        res = await session.execute(q)
        user = res.scalar_one_or_none()
        if not user:
            return False
        new_balance = (user.balance or 0) + amount
        if new_balance < 0:
            return False
        user.balance = new_balance
        if amount > 0:
            user.total_wins = (user.total_wins or 0) + amount
        else:
            user.total_losses = (user.total_losses or 0) + (-amount)
        session.add(user)
        await session.commit()
        return True

async def add_game_history(user_id: int, game: str, bet: float, payout: float, result: str):
    async with AsyncSessionLocal() as session:
        gh = models.GameHistory(user_id=user_id, game=game, bet=bet, payout=payout, result=result)
        session.add(gh)
        await session.commit()
        return gh
