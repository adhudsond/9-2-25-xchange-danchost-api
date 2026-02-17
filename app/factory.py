from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .exception_handlers import exception_handlers
from app.routers import app_router  # adjust import as needed


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.
    Includes CORS middleware, routers, and exception handlers.
    """
    app = FastAPI(title="FastAPI Starter")

    # ✅ Add CORS middleware immediately after app creation
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173",  # React dev server
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers after middleware
    app.include_router(app_router)

    # Attach centralized exception handlers
    for exc_class, handler in exception_handlers.items():
        app.add_exception_handler(exc_class, handler)

    return app
