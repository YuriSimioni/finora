from dataclasses import dataclass

from app.enums.users import UserRoles, UserStatus


@dataclass
class User:
    id: str
    login: str
    password: str
    name: str
    surname: str
    email: str
    created_at: str
    role: UserRoles = UserRoles.VIEWER
    active: UserStatus = UserStatus.ACTIVE