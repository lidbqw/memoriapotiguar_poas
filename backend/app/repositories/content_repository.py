from sqlmodel import Session, select

from app.domain.entities import Gastronomia, Historia


class ContentRepository:
    def __init__(self, session: Session):
        self.session = session

    def list_historias(self) -> list[Historia]:
        return list(self.session.exec(select(Historia).order_by(Historia.id)).all())

    def list_gastronomias(self) -> list[Gastronomia]:
        return list(self.session.exec(select(Gastronomia).order_by(Gastronomia.id)).all())
