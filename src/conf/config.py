import os
from pathlib import Path
from pydantic import EmailStr, SecretStr

try:
    from dotenv import load_dotenv

    _env_path = Path(".") / ".env"
    if _env_path.exists():
        load_dotenv(dotenv_path=_env_path)
except Exception:
    pass


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if value is None or value == "":
        raise RuntimeError(f"Environment variable {name} is required")
    return value


class Config:
    DB_URL: str = get_required_env("DB_URL")

    JWT_SECRET: str = get_required_env("JWT_SECRET")
    JWT_ALGORITHM: str = get_required_env("JWT_ALGORITHM")
    JWT_EXPIRATION_SECONDS: int = int(get_required_env("JWT_EXPIRATION_SECONDS"))

    MAIL_USERNAME: EmailStr = get_required_env("MAIL_USERNAME")
    MAIL_PASSWORD: SecretStr = SecretStr(get_required_env("MAIL_PASSWORD"))
    MAIL_FROM: EmailStr = get_required_env("MAIL_FROM")
    MAIL_PORT: int = int(get_required_env("MAIL_PORT"))
    MAIL_SERVER: str = get_required_env("MAIL_SERVER")
    MAIL_FROM_NAME: str = get_required_env("MAIL_FROM_NAME")
    MAIL_STARTTLS: bool = get_required_env("MAIL_STARTTLS").lower() == "true"
    MAIL_SSL_TLS: bool = get_required_env("MAIL_SSL_TLS").lower() == "true"
    USE_CREDENTIALS: bool = get_required_env("USE_CREDENTIALS").lower() == "true"
    VALIDATE_CERTS: bool = get_required_env("VALIDATE_CERTS").lower() == "true"

    ORIGINS: list[str] = get_required_env("ORIGINS").split(",")

    CLOUDINARY_NAME: str = get_required_env("CLOUDINARY_NAME")
    CLOUDINARY_API_KEY: str = get_required_env("CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET: str = get_required_env("CLOUDINARY_API_SECRET")


config = Config()