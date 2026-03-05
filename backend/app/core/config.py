from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "AI Agent Dashboard"
    APP_VERSION: str = "0.1.0"
    DATABASE_URL: str = "sqlite:///./dashboard.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    class Config:
        env_file = ".env"

settings = Settings()
