from pydantic import BaseModel


class PromptResponse(BaseModel):
    response: str


'''
Files:
- backend/app/schemas/request.py
- backend/app/schemas/response.py

Purpose:
Define strict API contracts for input and output between frontend and backend.

What They Do:
- PromptRequest enforces that incoming requests contain a `prompt: str`.
- PromptResponse guarantees that responses return `response: str`.
- Both inherit from Pydantic BaseModel for validation and type enforcement.

Why This Matters:
- Enables automatic request validation in FastAPI.
- Prevents malformed input from reaching the service layer.
- Ensures consistent response structure for frontend consumption.
- Generates automatic OpenAPI/Swagger documentation.
- Enforces a clear boundary between API layer and business logic.

Architectural Role:
Config Layer 
Service Layer 
Schema Layer (Contract enforcement layer)
API Layer ⏳ (to be done)
Frontend ⏳ (to be done)

These schemas formalize the interface and make the backend predictable,
type-safe, and production-aligned.
'''
