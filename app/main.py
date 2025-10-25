"""
Main entrypoint for the AI Job Match backend.

- Registers all API routers
- Configures logging and settings
- Prepares the FastAPI app for local development
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth_routes, profile_routes, match_routes, job_routes
from app.core.config import settings
from app.core.logging_config import configure_logging

# Initialize app
app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
)

# Configure logging
configure_logging()

# Allow frontend/local testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # open for MVP; tighten later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_routes.router, prefix="/auth")
app.include_router(profile_routes.router, prefix="/profile")
app.include_router(match_routes.router, prefix="/match")
app.include_router(job_routes.router, prefix="/jobs")

@app.get("/")
def root():
    """Simple health check endpoint."""
    return {"message": f"{settings.APP_NAME} backend is running."}


@app.on_event("startup")
def startup_event():
    """Executed once when the app starts."""
    print(f"Starting {settings.APP_NAME} in {settings.APP_ENV} mode.")


@app.on_event("shutdown")
def shutdown_event():
    """Executed once when the app stops."""
    print("Shutting down server gracefully.")


# Local dev entrypoint
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info",
    )
