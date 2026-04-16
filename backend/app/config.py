from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # 从 .env 与系统环境变量加载配置。
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    database_url: str = "postgresql+psycopg2://postgres:postgres@localhost:15432/haoshijia"
    llm_base_url: str = "https://ai.novacode.top/v1"
    llm_api_key: str = ""
    llm_model: str = "gpt-4o-mini"


settings = Settings()
