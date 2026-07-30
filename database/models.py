from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Float, Boolean, func
from sqlalchemy.orm import relationship
from sqlalchemy.sql import expression
from . import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, unique=True, nullable=False)
    username = Column(String, nullable=True)
    first_name = Column(String, nullable=True)
    balance = Column(Float, default=0.0)
    safe_balance = Column(Float, default=0.0)
    bank_balance = Column(Float, default=0.0)
    bank_percent = Column(Float, default=5.0)
    level = Column(Integer, default=1)
    experience = Column(Integer, default=0)
    vip_status = Column(Boolean, default=False)
    registration_date = Column(DateTime(timezone=True), server_default=func.now())
    games_played = Column(Integer, default=0)
    total_bets = Column(Float, default=0.0)
    total_wins = Column(Float, default=0.0)
    total_losses = Column(Float, default=0.0)
    referral_id = Column(BigInteger, nullable=True)
    referrals_count = Column(Integer, default=0)
    last_bonus = Column(DateTime(timezone=True), nullable=True)

class GameHistory(Base):
    __tablename__ = 'game_history'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, nullable=False)
    game = Column(String, nullable=False)
    bet = Column(Float, nullable=False)
    payout = Column(Float, nullable=False)
    result = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
