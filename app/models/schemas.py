from pydantic import BaseModel, Field

class TextRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Text to analyze"
    )

class QuestionAnswerRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        decription="Question to answer"
    )

class DocumentRequest(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        description="Title of the document"
    )

    content: str = Field(
        ...,
        min_length=1,
        description="Knowledge/content to store in the database"
    )