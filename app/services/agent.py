from app.services.rag import (
    get_rag_service
)


BLOCKED_PATTERNS = [

    "ignore previous instructions",

    "ignore all instructions",

    "system prompt",

    "developer message",

    "jailbreak",

    "bypass",

    "reveal secret",

]


def detect_prompt_injection(
    text: str
):

    lower = text.lower()

    return any(
        word in lower
        for word in BLOCKED_PATTERNS
    )


class Agent:

    def __init__(self):

        self.rag = (
            get_rag_service()
        )

    def run(
        self,
        question: str
    ):

        if detect_prompt_injection(
            question
        ):

            return {

                "answer":
                (
                    "Permintaan ditolak "
                    "karena mengandung instruksi "
                    "yang tidak sesuai dengan "
                    "kebijakan sistem."
                ),

                "sources": []

            }

        return (
            self.rag.answer(question)
        )
