import logging
import sys
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import JSONResponse
from functools import wraps
from typing import Callable, Any

def setup_logging():
    """
    Set up logging configuration for the application.
    """
    # Create a custom logger
    logger = logging.getLogger("physical_ai_textbook")
    logger.setLevel(logging.DEBUG)

    # Create handlers
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.DEBUG)

    # Create formatters and add to handlers
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(formatter)

    # Add handlers to the logger
    if not logger.handlers:
        logger.addHandler(console_handler)

    return logger

def log_user_story_1_operations(func: Callable) -> Callable:
    """
    Decorator to log operations related to User Story 1 (Student Learning Physical AI Concepts).
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        logger = setup_logging()
        func_name = func.__name__

        # Log the start of the operation
        logger.info(f"[USER STORY 1] Starting operation: {func_name}")

        try:
            # Execute the function
            result = await func(*args, **kwargs)

            # Log successful completion
            logger.info(f"[USER STORY 1] Operation {func_name} completed successfully")

            return result
        except Exception as e:
            # Log any errors
            logger.error(f"[USER STORY 1] Operation {func_name} failed with error: {str(e)}")
            raise

    return wrapper

def add_error_handlers(app: FastAPI):
    """
    Add error handlers to the FastAPI application.
    """
    logger = setup_logging()

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request, exc):
        logger.error(f"HTTP error: {exc.status_code} - {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail},
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc):
        logger.error(f"Validation error: {exc}")
        return JSONResponse(
            status_code=422,
            content={"detail": exc.errors()},
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request, exc):
        logger.error(f"General error: {exc}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    # Add the logger to the app state for use in other parts of the application
    @app.on_event("startup")
    async def startup_event():
        logger.info("Application starting up")

    @app.on_event("shutdown")
    async def shutdown_event():
        logger.info("Application shutting down")

# Create a logger instance for general use
logger = setup_logging()