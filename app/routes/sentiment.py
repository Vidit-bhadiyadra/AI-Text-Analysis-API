from fastapi import APIRouter

from app.models.schemas import TextRequest
from app.services.sentiment import analyze_sentiment

router = APIRouter(
    prefix="/sentiment",
    tags=["sentiment Analysis"]
)

@router.post("/")
def sentiment_analysis(request: TextRequest):
    result = analyze_sentiment(request.text)

    return{
        "text": request.text,
        "sentiment": result["label"],
        "score": result["score"]
    }