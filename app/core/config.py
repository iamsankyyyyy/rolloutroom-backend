from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str
    OPENAI_API_KEY: str  # ✅ Add this

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",  # Optional safety
    )


settings = Settings()