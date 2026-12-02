import re

from sqlalchemy.orm import Session

from app.database.models import Document


STOP_WORDS = {
    "what",
    "who",
    "when",
    "where",
    "why",
    "how",
    "is",
    "are",
    "was",
    "were",
    "the",
    "a",
    "an",
    "in",
    "on",
    "of",
    "to",
    "for",
    "did",
    "do",
    "does",
    "news",
    "story",
    "they",
    "them",
    "their",
}


def tokenize(text: str):
    return re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())


def search_knowledge(question: str, db: Session):

    question_words = tokenize(question)

    words = [
        word
        for word in question_words
        if word not in STOP_WORDS
    ]

    documents = db.query(Document).all()

    best_document = None
    best_score = 0

    for document in documents:

        title_words = set(tokenize(document.title))
        content_words = set(tokenize(document.content))

        score = 0

        for word in words:

            # Strong match in title
            if word in title_words:
                score += 10

            # Match in article content
            if word in content_words:
                score += 1

        if score > best_score:
            best_score = score
            best_document = document

    return best_document