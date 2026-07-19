from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):

    question: str = Field(
        ...,
        description="Pertanyaan pengguna terkait dokumen internal NusantaraCare"
    )


class SourceCitation(BaseModel):

    document: str

    chunk: int


class AnswerResponse(BaseModel):

    answer: str

    sources: list[SourceCitation]
