from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    secret_key: SecretStr
    app_env: str = "dev"
    github_webhook_secret: SecretStr
    github_app_id: str
    github_private_key_path: str


settings = Settings()
