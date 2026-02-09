# config.py
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Configurações de E-mail
    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_FROM: str
    MAIL_PORT: int = 587
    MAIL_SERVER: str = "smtp.gmail.com"
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False
    MAIL_DEBUG: bool = False

    # Configurações de Segurança (JWT)
    # O Pydantic vai buscar SECRET_KEY e ACCESS_TOKEN_EXPIRE_MINUTES no seu .env
    SECRET_KEY: str = "uma-string-muito-secreta-e-longa-aqui" 
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# Instância global para ser usada no projeto
settings = Settings()