from pydantic import BaseSettings

class Settings(BaseSettings):
    BOT_TOKEN: str = "REPLACE_WITH_YOUR_BOT_TOKEN"
    OWNER_ID: int = 123456789
    DATABASE_URL: str = "sqlite+aiosqlite:///./casino.db"
    ADMIN_CHANNEL: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
