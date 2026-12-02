from fastapi import FastAPI

from app.database.connection import engine, Base
from app.database import models

from app.routes.sentiment import router as sentiment_router
from app.routes.summarize import router as summarize_router
from app.routes.classify import router as classify_router
from app.routes.qa import router as qa_router
from app.routes.documents import router as documents_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Text Analysis API",
    description="API for summarizing, sentiment analysis, text classification, and question answering",
    version="1.0.0"
)

app.include_router(sentiment_router)
app.include_router(summarize_router)
app.include_router(classify_router)
app.include_router(qa_router)
app.include_router(documents_router)

@app.get("/")
def root():
    return{
        "message": "AI Text Analysis API is running",
        "status": "Success"
    }

@app.get("/health")
def health_check():
    return{
        "status": "healthy"
    }