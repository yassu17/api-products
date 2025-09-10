"""Configuration du projet FastAPI + MongoDB + JWT + RabbitMQ pour l'API Products."""
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Paramètres de configuration chargés automatiquement via un fichier .env."""
    APP_NAME: str = "PayeTonKawa API Products"

    PORT: int = 8003
    INTERNAL_JWT: str = "dev-internal-token"

    MONGO_URI: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "products_db"

    JWT_SECRET: str = "your_jwt_secret"
    JWT_ALGORITHM: str = "HS256"

    RABBITMQ_URL: str = "amqp://guest:guest@localhost:5672/"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Charge .env (et on tolère les clés en plus par sécurité)
    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent / ".env",
        extra="ignore"
    )

settings = Settings()