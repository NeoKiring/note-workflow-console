from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = "local"
    app_debug: bool = True
    app_title: str = "Note Workflow Console"
    database_url: str = "sqlite:///./note_workflow_console.db"
    content_root: str = "./content/projects"
    secret_key: str = "change-me"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
