from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging
import traceback
from app.schemas.response import APIResponse
from datetime import datetime

logger = logging.getLogger(__name__)

async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    """
    Handle HTTP exceptions
    """
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")

    return JSONResponse(
        status_code=exc.status_code,
        content=APIResponse(
            success=False,
            message=f"HTTP Error {exc.status_code}",
            error=str(exc.detail),
            timestamp=datetime.now().isoformat()
        ).model_dump(mode="json")
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle request validation errors
    """
    logger.error(f"Validation Error: {exc}")

    errors = []
    for error in exc.errors():
        errors.append({
            "loc": error["loc"],
            "msg": error["msg"],
            "type": error["type"]
        })

    return JSONResponse(
        status_code=422,
        content=APIResponse(
            success=False,
            message="Validation Error",
            error="Request validation failed",
            data={"errors": errors},
            timestamp=datetime.now().isoformat()
        ).model_dump(mode="json")
    )


async def general_exception_handler(request: Request, exc: Exception):
    """
    Handle general exceptions
    """
    logger.error(f"General Exception: {exc}")
    logger.error(traceback.format_exc())

    return JSONResponse(
        status_code=500,
        content=APIResponse(
            success=False,
            message="Internal Server Error",
            error="An unexpected error occurred",
            timestamp=datetime.now().isoformat()
        ).model_dump(mode="json")
    )


# Register middleware in main app
def register_error_handlers(app):
    """
    Register error handlers with the FastAPI app
    """
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)