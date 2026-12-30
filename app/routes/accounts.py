from flask import Blueprint, render_template
from flask_login import current_user, login_required
from app.decorators.users import role_required
from app.enums.users import UserRoles
from app.services.accounts import AccountServices


account_bp = Blueprint("account", __name__, url_prefix="/account")

@account_bp.route("/")
@login_required
@role_required(UserRoles.ADMINISTRATOR, UserRoles.BILLING)
def index():
    return render_template("account/index.html",
                           current_user=current_user,
                           account_active_numbers=len(AccountServices.get_active_accounts()),
                           list_account=AccountServices.get_all_accounts()
                            )