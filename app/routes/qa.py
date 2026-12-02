from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.schemas import QuestionAnswerRequest
from app.services.knowledge_search import search_knowledge
from app.services.question_answering import answer_question


router = APIRouter(
    prefix="/qa",
    tags=["Question Answering"]
)


@router.post("/")
def question_answering(
    request: QuestionAnswerRequest,
    db: Session = Depends(get_db)
):
    # 1. Search the database using the question
    document = search_knowledge(
        request.question,
        db
    )

    # 2. If nothing relevant was found
    if not document:
        return {
            "question": request.question,
            "answer": "I could not find relevant information in the database."
        }

    # 3. Use the document content as context for the QA model
    result = answer_question(
        context=document.content,
        question=request.question
    )

    # 4. Return the answer
    return {
        "question": request.question,
        "answer": result["answer"],
        "source": document.title,
        "score": result["score"]
    }