from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    app_name: str
    debug: bool = False
    port: int = 8000

    model_config = {
        "env_file": str(Path(__file__).parent.parent / ".env"),  # プロジェクトルートの.env
        "env_file_encoding": "utf-8",
    }

