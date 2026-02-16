from fastapi import FastAPI
from app.api.v1.endpoints import chat

app = FastAPI(
    title="Question Answer App",
    version="1.0.0"
)

# Register version API Routes
app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])

'''
File: backend/app/main.py

Purpose:
Assembles and initializes the FastAPI application.

What It Does:
- Creates the FastAPI app instance with metadata (title, version).
- Registers the versioned chat router using `include_router`.
- Applies a URL prefix (`/api/v1`) for structured API versioning.
- Groups endpoints under the "Chat" tag for organized Swagger docs.

Why This Matters:
- Keeps app initialization separate from route definitions.
- Enables clean API version control.
- Supports modular scaling as more routers are added.
- Acts as the application container that ties all backend layers together.

Architectural Role:
Final assembly layer connecting:
Config → Service → Schemas → API Routes → FastAPI App
'''
