"""Centralized exception handlers for FastAPI application."""

from fastapi import Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from pydantic import ValidationError

from .exceptions import ORMError


async def request_validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> Response:
    errors = [
        {
            "part": ".".join(str(x) for x in err.get("loc", ())),
            "msg": err.get("msg", "Invalid request"),
        }
        for err in exc.errors()
    ]
    return JSONResponse(status_code=400, content={"errors": errors})


async def field_validation_exception_handler(
    request: Request, exc: RequestValidationError | ValidationError
) -> Response:
    errors = [
        {
            "field": ".".join(str(x) for x in err.get("loc", ())),
            "msg": err.get("msg", "Invalid value"),
        }
        for err in exc.errors()
    ]
    return JSONResponse(status_code=400, content={"errors": errors})


async def orm_exception_handler(request: Request, exc: ORMError) -> Response:
    return JSONResponse(status_code=500, content={"errors": [{"msg": str(exc)}]})


async def http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> Response:
    # 🔹 Ignore OPTIONS preflight requests
    if request.method == "OPTIONS":
        return JSONResponse(status_code=200, content={"detail": "OK"})

    # Handle 404 errors
    if exc.status_code == 404:
        return JSONResponse(
            status_code=404, content={"errors": [{"msg": exc.detail or "Not found"}]}
        )

    # Handle all other HTTP exceptions consistently
    return JSONResponse(
        status_code=exc.status_code,
        content={"errors": [{"msg": exc.detail or "HTTP error"}]},
    )


# Centralized exception handlers dictionary
exception_handlers = {
    RequestValidationError: request_validation_exception_handler,
    ValidationError: field_validation_exception_handler,
    ORMError: orm_exception_handler,
    StarletteHTTPException: http_exception_handler,
}
