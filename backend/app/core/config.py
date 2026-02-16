from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    huggingface_api_token: str

    class Config:
        env_file = ".env"


settings = Settings()



'''
File: backend/app/core/config.py

Purpose:
Centralized configuration layer for environment variables and secrets.

What It Does:
- Uses BaseSettings from `pydantic-settings` (Pydantic v2 compatible).
- Automatically loads variables from the `.env` file.
- Enforces presence and type of `HUGGINGFACE_API_TOKEN`.
- Exposes a global `settings` instance for structured config access across the app.

Why This Approach:
- Prevents hardcoding secrets in source code.
- Keeps configuration separate from business logic.
- Enables environment-based deployment (dev/staging/prod).
- Provides type validation and fail-fast behavior at startup.
- Scales cleanly as more configuration fields are added.

Version Note:
In Pydantic v2, `BaseSettings` was moved to the `pydantic-settings` package,
which is why we import from `pydantic_settings` instead of `pydantic`.

Architectural Role:
Config Layer → Service Layer → API Layer → Frontend

This file establishes secure, production-ready configuration handling
using the modern Pydantic v2 ecosystem.
'''
