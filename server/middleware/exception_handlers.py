from fastapi import Request
from fastapi.responses import JSONResponse
from logger import logger


async def catch_exception_middleware(request: Request, call_next):
    try:
        return await call_next(Request)
    except Exception as exc:
        logger.exception(f"Unhandled Exception: {str()}")
        return JSONResponse(
            status_code=500,
            content={"error": "Internal Server Error", "details": str(exc)}
        )
