
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    APP_ENV = os.getenv("APP_ENV", "development").strip().lower()

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")

    SIMILARITY_THRESHOLD = float(
        os.getenv("SIMILARITY_THRESHOLD", "0.42")
    )

    DATABASE_PATH = os.getenv(
        "DATABASE_PATH", "instance/intellifaq.db"
    )

    MAX_CONTENT_LENGTH = 2 * 1024 * 1024

    @classmethod
    def validate(cls, config):
        """Validate application configuration."""

        threshold = config.get("SIMILARITY_THRESHOLD")

        if not isinstance(threshold, (int, float)) or not 0 <= threshold <= 1:
            raise RuntimeError(
                "SIMILARITY_THRESHOLD must be between 0 and 1."
            )
