import os
from functools import lru_cache

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


DEFAULT_BASE_URL = (
    "https://api.notispaces.cloud/v1"
)

DEFAULT_MODEL = "notispace-v1"

DEFAULT_EMBEDDING_MODEL = (
    "notispace/ns-embed"
)


@lru_cache(maxsize=1)
def get_openai_client():

    api_key = os.getenv(
        "OPENAI_API_KEY",
        ""
    ).strip()

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY belum dikonfigurasi"
        )

    return OpenAI(
        api_key=api_key,
        base_url=os.getenv(
            "OPENAI_BASE_URL",
            DEFAULT_BASE_URL
        )
    )


def get_model():

    return os.getenv(
        "OPENAI_MODEL",
        DEFAULT_MODEL
    )


def get_embedding_model():

    return os.getenv(
        "EMBEDDING_MODEL",
        DEFAULT_EMBEDDING_MODEL
    )


def get_chroma_path():

    return os.getenv(
        "CHROMA_PATH",
        "data/chroma"
    )
