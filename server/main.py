from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middleware.exception_handlers import catch_exception_middleware
from routes.upload_pdfs import router as upload_router
from routes.ask_question import router as ask_router
from logger import logger


app = FastAPI(
    title="Medical Assistant API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


app.middleware("https")(catch_exception_middleware)


app.include_router(upload_router, tags=["PDF Upload"])
app.include_router(ask_router, tags=["Question Answering"])


@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "Medical AI Assistant API is running."
    }


if __name__ == "__main__":
    import uvicorn

    logger.info("Starting FastAPI Uvicorn SErver...")

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
