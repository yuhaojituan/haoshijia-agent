from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://user:password@localhost/haoshijia"
    openai_api_key: str = ""
    chroma_persist_directory: str = "./data/chroma"

    class Config:
        env_file = ".env"

settings = Settings()
