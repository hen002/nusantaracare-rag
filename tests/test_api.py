from fastapi.testclient import TestClient

from unittest.mock import patch, MagicMock

from app.main import app


client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200

    assert (
        response.json()["status"]
        ==
        "running"
    )


def test_rag_answer():

    mock_agent = MagicMock()

    mock_agent.run.return_value = {

        "answer":
        "Prosedur tersedia dalam dokumen.",

        "sources":
        [
            {
                "document":
                "nusantaracare_panduan_operasional_internal_v2.md",

                "chunk":
                3
            }
        ]

    }

    with patch(
        "app.routes.agent",
        mock_agent
    ):

        response = client.post(

            "/api/ask",

            json={
                "question":
                "Bagaimana prosedur?"
            }

        )

    assert response.status_code == 200

    body = response.json()

    assert (
        body["answer"]
        ==
        "Prosedur tersedia dalam dokumen."
    )

    assert len(
        body["sources"]
    ) == 1
