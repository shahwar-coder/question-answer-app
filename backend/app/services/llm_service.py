from langchain_huggingface import HuggingFaceEndpoint
from app.core.config import settings


class LLMService:
    """
    Encapsulates all LLM-related logic.
    """

    def __init__(self):
        self.llm = HuggingFaceEndpoint(
            repo_id="google/flan-t5-base",
            huggingfacehub_api_token=settings.huggingface_api_token,
            task="text-generation",
            temperature=0.3,
        )

    def generate(self, prompt: str) -> str:
        return self.llm.invoke(prompt)


# Singleton instance used across the app
llm_service = LLMService()


'''
File: backend/app/services/llm_service.py

Purpose:
Encapsulates all Hugging Face LLM integration inside a dedicated service layer.

What It Does:
- Initializes a HuggingFaceEndpoint using the API token from the config layer.
- Wraps model invocation inside a clean `generate()` method.
- Exposes a singleton instance (`llm_service`) reused across the application.

Why This Design:
- Keeps model/provider logic separate from API routes.
- Prevents re-initializing the model on every request.
- Centralizes business logic related to inference.
- Makes provider switching (e.g., OpenAI) isolated to this file only.
- Improves testability and future extensibility (chains, memory, prompts).

Architectural Role:
Config Layer → Service Layer (this file) → API Layer → Frontend

This file represents the business logic core and abstracts the external LLM provider cleanly.
'''
