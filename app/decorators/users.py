from functools import wraps

from flask import flash, redirect, url_for
from flask_login import current_user, login_required

from app.enums.users import UserRoles


def role_required(*roles: UserRoles):

    def decorator(func):

        @wraps(func)
        @login_required
        def decorated_view(*args, **kwargs):

            if current_user.role not in roles:
                flash(
                    "Você não possui permissão para acessar esta página.",
                    "danger"
                )
                return redirect(url_for("dashboard.index"))

            return func(*args, **kwargs)

        return decorated_view

    return decorator