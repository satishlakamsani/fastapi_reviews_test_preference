from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
from .database import engine, Base
from . import routes
from .logger import logger

app = FastAPI(title="Customer Preferences and Reviews API")
app.include_router(routes.router)

@app.on_event("startup")
async def startup_event():
    logger.info("Starting up and creating tables if not exist")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables ready")

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        logger.info(f"Request: {request.method} {request.url}")
        response = await call_next(request)
        logger.info(f"Response: {response.status_code}")
        return response

app.add_middleware(LoggingMiddleware)
