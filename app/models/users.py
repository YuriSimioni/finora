from typing import Any
from uuid import uuid4
from datetime import datetime, timezone
from flask_login import UserMixin, current_user
from sqlalchemy import (
    Integer,
    String,
    DateTime,
    Enum as SAEnum
)
from sqlalchemy.orm import Mapped, mapped_column
from zoneinfo import ZoneInfo
from app.core.extensions import db
from app.enums.users import UserRoles, UserStatus


class User(db.Model, UserMixin):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="Primary key"
    )

    uuid: Mapped[str] = mapped_column(
        String(32),
        unique=True,
        nullable=False,
        default=lambda: uuid4().hex,
        comment="Public user identifier"
    )

    login: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
        comment="Login for system access"
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Hashed user password"
    )

    name: Mapped[str] = mapped_column(
        String(100),
        comment="First name",
        nullable=False
    )

    surname: Mapped[str] = mapped_column(
        String(100),
        comment="Last name",
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        comment="Email of user",
        unique=True,
        nullable=False
    )

    role: Mapped[UserRoles] = mapped_column(
        SAEnum(UserRoles, name="user_roles"),
        comment="Role user in system",
        nullable=False,
        default=UserRoles.VIEWER
    )

    status: Mapped[UserStatus] = mapped_column(
        SAEnum(UserStatus, name="user_status"),
        comment="Account status",
        nullable=False,
        default=UserStatus.ACTIVE
    )
    
    last_login: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        comment="Last datetime user login",
        nullable=True,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        comment="Joined datetime",
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )
    
    @property
    def is_banned(self) -> bool:
        return self.status == UserStatus.BANNED


    @property
    def is_active(self) -> bool:  # type: ignore[override]
        return self.status == UserStatus.ACTIVE

    @property
    def get_last_login(self) -> str | Any:

        if self.last_login is None:
            return None

        local_date = self.last_login.replace(
            tzinfo=ZoneInfo("UTC")
        ).astimezone(ZoneInfo("America/Sao_Paulo"))

        return local_date
                