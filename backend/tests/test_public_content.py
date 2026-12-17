from sqlmodel import Session

from app.domain.entities import Gastronomia, Historia


def test_public_content_lists_are_available_without_authentication(client):
    assert client.get("/content/historias").status_code == 200
    assert client.get("/content/gastronomias").json() == []


def test_public_content_returns_saved_records(client, db_engine):
    with Session(db_engine) as session:
        session.add(
            Historia(
                titulo="Castelo do Engady",
                resumo="Um marco cultural do Seridó.",
                conteudo="História completa do Castelo.",
            )
        )
        session.add(
            Gastronomia(
                titulo="Recanto da Tapera",
                resumo="Comida regional.",
                conteudo="Descrição completa do restaurante.",
            )
        )
        session.commit()

    historia = client.get("/content/historias").json()
    gastronomia = client.get("/content/gastronomias").json()

    assert historia[0]["titulo"] == "Castelo do Engady"
    assert historia[0]["conteudo"] == "História completa do Castelo."
    assert gastronomia[0]["titulo"] == "Recanto da Tapera"
    assert gastronomia[0]["resumo"] == "Comida regional."
