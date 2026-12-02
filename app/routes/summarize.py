from fastapi import APIRouter

from app.models.schemas import TextRequest
from app.services.summarizer import summarize_text

router = APIRouter(
    prefix="/summarize",
    tags=["text summarization"]
)

@router.post("/")
def summarize(request: TextRequest):
    summary = summarize_text(request.text)

    return{
        "text": request.text,
        "summary": summary
    }
