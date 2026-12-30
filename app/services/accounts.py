from sqlalchemy import select
from app.models.accounts import Account
from app.core.extensions import db


class AccountServices:

    @staticmethod
    def get_active_accounts():
        return db.session.scalars(
            select(Account).where(Account.is_active == 1)
        ).all()
        
    @staticmethod
    def get_all_accounts():
        return db.session.scalars(
            select(Account)
        )
