from sqlmodel import Session

from app.domain.entities import Categoria, Gastronomia, Historia, User
from app.repositories.user_repository import UserRepository
from app.schemas.user import CategoriaCreate, ConteudoBase


class AdminService:
    def __init__(self, session: Session):
        self.repository = UserRepository(session)

    def create_categoria(self, payload: CategoriaCreate, current_user: User) -> Categoria:
        if self.repository.get_categoria_by_slug(payload.slug):
            raise ValueError("Categoria já existe")

        admin = self.repository.get_admin_record(current_user.id)
        return self.repository.add_categoria(
            Categoria(
                nome=payload.nome,
                slug=payload.slug,
                descricao=payload.descricao,
                administrador_id=admin.id if admin else None,
            )
        )

    def create_historia(self, payload: ConteudoBase, current_user: User) -> Historia:
        admin = self.repository.get_admin_record(current_user.id)
        return self.repository.add_historia(
            Historia(
                titulo=payload.titulo,
                resumo=payload.resumo,
                conteudo=payload.conteudo,
                imagem=payload.imagem,
                categoria_id=payload.categoria_id,
                usuario_id=current_user.id,
                administrador_id=admin.id if admin else None,
            )
        )

    def create_gastronomia(self, payload: ConteudoBase, current_user: User) -> Gastronomia:
        admin = self.repository.get_admin_record(current_user.id)
        return self.repository.add_gastronomia(
            Gastronomia(
                titulo=payload.titulo,
                resumo=payload.resumo,
                conteudo=payload.conteudo,
                imagem=payload.imagem,
                categoria_id=payload.categoria_id,
                usuario_id=current_user.id,
                administrador_id=admin.id if admin else None,
            )
        )
