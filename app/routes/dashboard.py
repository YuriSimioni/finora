from flask import Blueprint, render_template
from flask_login import current_user, login_required

from app.services.accounts import AccountServices

dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/dashboard"
)


@dashboard_bp.route("/")
@login_required
def index():
    return render_template("dashboard/index.html", current_user=current_user, accounts_list=len(AccountServices.get_active_accounts()))