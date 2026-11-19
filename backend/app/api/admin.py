from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.api.users import get_current_admin_user
from app.database.session import get_session
from app.domain.entities import User
from app.schemas.user import CategoriaCreate, CategoriaRead, GastronomiaCreate, GastronomiaRead, HistoriaCreate, HistoriaRead
from app.services.admin_service import AdminService

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/categorias", response_model=CategoriaRead, status_code=status.HTTP_201_CREATED)
def create_categoria(
    categoria: CategoriaCreate,
    current_user: User = Depends(get_current_admin_user),
    session: Session = Depends(get_session),
):
    try:
        return AdminService(session).create_categoria(categoria, current_user)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Categoria já existe")


@router.post("/historias", response_model=HistoriaRead, status_code=status.HTTP_201_CREATED)
def create_historia(
    historia: HistoriaCreate,
    current_user: User = Depends(get_current_admin_user),
    session: Session = Depends(get_session),
):
    return AdminService(session).create_historia(historia, current_user)


@router.post("/gastronomias", response_model=GastronomiaRead, status_code=status.HTTP_201_CREATED)
def create_gastronomia(
    gastronomia: GastronomiaCreate,
    current_user: User = Depends(get_current_admin_user),
    session: Session = Depends(get_session),
):
    return AdminService(session).create_gastronomia(gastronomia, current_user)


@router.get("/me")
def admin_me(current_user: User = Depends(get_current_admin_user)):
    return {"id": current_user.id, "nome": current_user.nome, "email": current_user.email, "is_admin": current_user.is_admin}
