from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    redis_url: str
    cookie_key: str
    auth_api_url: str
    frontend_url: str
    admin_api_key: str | None = None

    # Compose and local shell environments may contain infrastructure values
    # that are intentionally not backend settings (POSTGRES_*, *_PORT, etc.).
    # Ignore those keys while still requiring the backend's own configuration.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
