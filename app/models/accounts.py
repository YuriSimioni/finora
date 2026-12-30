import datetime
from uuid import uuid4
from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, DateTime, desc
from sqlalchemy.orm import Mapped, mapped_column
from app.core.extensions import db
from app.models.users import User
from datetime import datetime, timezone

class Account(db.Model):
    __tablename__: str = "accounts"
    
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
        comment="Public account identifier"
    )
    
    owner_id: Mapped[int] = mapped_column(
        ForeignKey(User.id),
        comment="ID of user create account",
        nullable=False
    )
    
    name: Mapped[str] = mapped_column(
        String(80),
        unique=True,
        nullable=False,
        comment="Name of account"
    )
    
    description: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        comment="Description for account"
    )
    
    initial_balance: Mapped[float] = mapped_column(
        Float(),
        nullable=False,
        default=0,
        comment="Balance initial"
    )
    
    is_active: Mapped[bool] = mapped_column(
        Boolean(),
        default=True,
        nullable=False,
        comment="Account is active"
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        comment="Created datetime",
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )
        
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        comment="Last info update",
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )
    
    owner = db.relationship(
        "User",
        foreign_keys=[owner_id],
        backref="accounts"
    )
        
    def __init__(
        self,
        owner_id: int,
        name: str,
        description: str,
        initial_balance: float | int,
        is_active: bool = True,
    ):
        self.owner_id = owner_id
        self.name = name
        self.description = description
        self.initial_balance = initial_balance
        self.is_active = is_active
        