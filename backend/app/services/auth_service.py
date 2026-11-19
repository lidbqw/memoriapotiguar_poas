from sqlmodel import Session

from app.domain.entities import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.utils.security import get_password_hash, verify_password


def get_user_by_email(session: Session, email: str) -> User | None:
    return UserRepository(session).get_by_email(email)


def create_user(session: Session, user_create: UserCreate) -> User:
    user = User(
        nome=user_create.nome,
        email=user_create.email,
        senha_hash=get_password_hash(user_create.senha),
        is_admin=False,
    )
    return UserRepository(session).add(user)


def authenticate_user(session: Session, email: str, senha: str) -> User | None:
    user = get_user_by_email(session, email)
    if not user or not verify_password(senha, user.senha_hash):
        return None
    return user
