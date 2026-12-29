from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # API key used to communicate with Gemini.
    gemini_api_key: str

    # Connection string for the hosted PostgreSQL database.
    database_url: str

    # AI models are configurable through the environment file.
    embedding_model: str = "gemini-embedding-001"
    generation_model: str = "gemini-2.5-flash"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
