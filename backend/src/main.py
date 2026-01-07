from fastapi import FastAPI
from .routers import chat, health, auth
from .middleware import add_middleware
from .logging import add_error_handlers
from .config import settings

app = FastAPI(
    title=settings.app_name,
    description="API for the Physical AI & Humanoid Robotics Textbook project",
    version=settings.app_version
)

# Add middleware
add_middleware(app)

# Add error handlers
add_error_handlers(app)

# Include routers
app.include_router(chat.router, prefix="/v1", tags=["chat"])
app.include_router(health.router, prefix="/v1", tags=["health"])
app.include_router(auth.router, prefix="/v1", tags=["auth"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)