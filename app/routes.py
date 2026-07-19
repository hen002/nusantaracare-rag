from fastapi import APIRouter, HTTPException

from app.schemas import (
    QuestionRequest,
    AnswerResponse
)

from app.services.agent import Agent


router = APIRouter()


agent = Agent()


@router.post(
    "/ask",
    response_model=AnswerResponse
)
def ask_document(
    request: QuestionRequest
):

    try:

        result = agent.run(
            request.question
        )

        return result

    except RuntimeError as e:

        raise HTTPException(
            status_code=503,
            detail=str(e)
        )
