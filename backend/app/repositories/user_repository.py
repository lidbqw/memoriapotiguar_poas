from sqlmodel import Session, select

from app.domain.entities import Administrador, Categoria, Gastronomia, Historia, User


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_email(self, email: str) -> User | None:
        return self.session.exec(select(User).where(User.email == email)).first()

    def get_by_id(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)

    def add(self, user: User) -> User:
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def get_admin_record(self, user_id: int) -> Administrador | None:
        return self.session.exec(
            select(Administrador).where(Administrador.usuario_id == user_id)
        ).first()

    def add_admin_record(self, user_id: int, cargo: str = "administrador") -> Administrador:
        record = Administrador(usuario_id=user_id, cargo=cargo)
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def add_categoria(self, categoria: Categoria) -> Categoria:
        self.session.add(categoria)
        self.session.commit()
        self.session.refresh(categoria)
        return categoria

    def get_categoria_by_slug(self, slug: str) -> Categoria | None:
        return self.session.exec(
            select(Categoria).where(Categoria.slug == slug)
        ).first()

    def add_historia(self, historia: Historia) -> Historia:
        self.session.add(historia)
        self.session.commit()
        self.session.refresh(historia)
        return historia

    def add_gastronomia(self, gastronomia: Gastronomia) -> Gastronomia:
        self.session.add(gastronomia)
        self.session.commit()
        self.session.refresh(gastronomia)
        return gastronomia
