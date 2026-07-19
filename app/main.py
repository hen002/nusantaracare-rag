from fastapi import FastAPI

from app.routes import router


app = FastAPI(

    title="NusantaraCare Internal AI Assistant",

    version="1.0.0",

    description="""
    Retrieval Augmented Generation Assistant.

    Semua jawaban hanya berasal dari:
    nusantaracare_panduan_operasional_internal_v2.md
    """
)


app.include_router(
    router,
    prefix="/api"
)


@app.get("/")
def root():

    return {

        "service":
        "NusantaraCare RAG Assistant",

        "status":
        "running"

    }
