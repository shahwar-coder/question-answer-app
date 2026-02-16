from fastapi import APIRouter
from app.schemas.response import PromptResponse
from app.schemas.request import PromptRequest
from app.services.llm_service import llm_service

router = APIRouter()

@router.post("/chat", response_model=PromptResponse)
def chat(request: PromptRequest):
    result = llm_service.generate(request.prompt)
    return PromptResponse(response=result)


'''
File: backend/app/api/v1/endpoints/chat.py

Purpose:
Defines the HTTP endpoint that exposes LLM functionality via a versioned API route.

What It Does:
- Creates an APIRouter instance for modular route management.
- Defines a POST endpoint at `/chat`.
- Validates incoming request body using PromptRequest schema.
- Calls the LLM service layer (`llm_service.generate()`).
- Returns a structured response using PromptResponse schema.

Why This Design:
- Separates HTTP handling from business logic.
- Ensures strict input/output contract enforcement.
- Keeps provider logic out of the API layer.
- Enables clean API versioning (`v1`).
- Automatically generates Swagger documentation.

Architectural Role:
Config Layer ✔
Service Layer ✔
Schema Layer ✔
API Endpoint Layer ✔  ← (HTTP interface)
App Wiring ⏳
Frontend ⏳

This file acts as the boundary between external clients (frontend) and internal business logic.
'''

# ==========

'''
Why Use APIRouter Instead of app.post()?

- Modularity: Organizes routes by feature (chat, rag, auth) instead of crowding main.py.
- Separation of Concerns: main.py initializes the app; routers define endpoints.
- Scalability: Supports clean growth as more endpoints are added.
- API Versioning: Easily attach prefixes like /api/v1, /api/v2.
- Maintainability: Improves testing, readability, and team collaboration.
- Industry Standard: Common production pattern in FastAPI applications.

Conceptually:
app = application container
router = modular route grouping for scalable architecture
'''
