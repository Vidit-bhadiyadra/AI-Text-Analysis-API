from fastapi import APIRouter

from app.models.schemas import TextRequest
from app.services.classifier import classify_text

router = APIRouter(
    prefix="/classify",
    tags=["Text Classification"]
)

@router.post("/")
def text_classification(request: TextRequest):
    result = classify_text(request.text)

    return {
        "text": request.text,
        "classification": result["labels"][0],
        "score": result["scores"][0]
    }