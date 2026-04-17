from pathlib import Path
import os

from dotenv import load_dotenv


def load_config() -> dict:
    """
    Load environment variables from a .env file if present.
    Returns project configuration values in a dictionary.
    """
    project_root = Path(__file__).resolve().parents[2]
    env_path = project_root / ".env"

    if env_path.exists():
        load_dotenv(env_path)

    return {
        "tfl_app_key": os.getenv("TFL_APP_KEY", "").strip(),
        "project_root": project_root,
    }
