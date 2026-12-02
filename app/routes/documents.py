from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Document
from app.models.schemas import DocumentRequest

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

@router.post("/")
def create_document(
    request: DocumentRequest,
    db: Session = Depends(get_db)
):
    document = Document(
        title=request.title,
        content=request.content
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return {
        "message": "Document added successfully",
        "id": document.id,
        "title": document.title
    }