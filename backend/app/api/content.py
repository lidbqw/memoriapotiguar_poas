from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.database.session import get_session
from app.repositories.content_repository import ContentRepository
from app.schemas.user import GastronomiaRead, HistoriaRead

router = APIRouter(prefix="/content", tags=["content"])


@router.get("/historias", response_model=list[HistoriaRead])
def list_historias(session: Session = Depends(get_session)):
    return ContentRepository(session).list_historias()


@router.get("/gastronomias", response_model=list[GastronomiaRead])
def list_gastronomias(session: Session = Depends(get_session)):
    return ContentRepository(session).list_gastronomias()
