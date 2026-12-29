
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.core.extensions import db
from app.core.security import hash_password, verify_password
from app.models.users import User
from app.enums.users import UserRoles, UserStatus


class UserServices:

    @staticmethod
    def authenticate(
        login: str,
        password: str
    ) -> tuple[User | None, str | None, str | None]:

        if not login or not password:
            return None, "Preencha os campos necessários.", "warning"

        user: User | None = db.session.scalar(
            select(User).where(User.login == login)
        )

        if user is None:
            return None, "Credenciais inválidas.", None

        if not verify_password(user.password_hash, password):
            return None, "Credenciais inválidas.", None

        if user.status == UserStatus.INACTIVE:
            return None, "Sua conta está desativada.", "warning"

        if user.status == UserStatus.BANNED:
            return None, "Sua conta foi banida.", None

        return user, None, None

    @staticmethod
    def register(
        login: str,
        password: str,
        name: str,
        surname: str,
        email: str
    ) -> tuple[User | None, str | None, str | None]:

        if not all([login, password, name, surname, email]):
            return None, "Campos faltando.", "warning"

        if len(login) < 4 or len(login) > 30:
            return None, "Login deve ter entre 4 e 30 caracteres.", "warning"

        if len(password) < 8:
            return None, "A senha deve ter no minímo 8 caracteres", "warning"

        existing_user = db.session.scalar(
            select(User).where(
                (User.login == login) | (User.email == email)
            )
        )

        if existing_user:
            return None, "Login ou email ja cadastrado.", "error"

        user = User(
            login=login,
            password_hash=hash_password(password),
            name=name,
            surname=surname,
            email=email,
            role=UserRoles.VIEWER,
            status=UserStatus.ACTIVE
        )

        try:
            db.session.add(user)
            db.session.commit()

            return user, "Usuário cadastrado com sucesso.", "success"

        except IntegrityError:
            db.session.rollback()
            return None, None, None

    @staticmethod
    def update_last_login(user: User) -> None:
        user.last_login = datetime.now(timezone.utc)
        db.session.commit()
        