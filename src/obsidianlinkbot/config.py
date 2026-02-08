from pydantic import BaseModel, Field
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class TelegramCfg(BaseModel):
    allowed_users: list[int] = []


class ObsidianBotCfg(BaseModel):
    vault_path: Path



class Settings(BaseSettings):
    telegram_bot_token: str = Field(validation_alias="TELEGRAM_TOKEN")

    config_path: Path = Path("./config.toml")

    model_config = SettingsConfigDict(
        env_file="./.env"
    )
