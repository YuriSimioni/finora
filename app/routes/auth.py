from flask import Blueprint, flash, render_template, request, redirect, url_for
from flask_login import current_user, login_user, logout_user
from pydantic import BaseModel, ValidationError
from app.schemas.users import SchemaUserLogin
from app.services.users import UserServices

auth_bp: Blueprint = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST", "GET"])
def login():
    
    if current_user.is_authenticated:
        flash("Você já esta autenticado.", "info")
        return redirect(url_for("dashboard.index"))
    
    if request.method == "POST":
        try:
            data_form: BaseModel = SchemaUserLogin.model_validate(
                request.form.to_dict()
            )
            
            user, error, category= UserServices.authenticate(login=data_form.login, password=data_form.password)
            
            if error:
                flash(error, category or "danger")
                return redirect(url_for("auth.login"))
            
            if user:
                login_user(user)
                UserServices.update_last_login(user)
                flash("Login realizado com sucesso.", "success")
                return redirect(url_for("dashboard.index"))
            
            
        except ValidationError as e:
            from app.core.validators import ERROR_MESSAGES, FIELD_LABELS
            for error in e.errors():
                field = str(error["loc"][0])
                error_type = error["type"]

                field_name = FIELD_LABELS.get(field, field)
                message = ERROR_MESSAGES.get(error_type, "Dados inválidos.")

                flash(f"{field_name}: {message}", "warning")

            return redirect(url_for("auth.login"))
    return render_template("auth/login.html")

@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("Você foi desconectado.", "success")
    return redirect(url_for("auth.login"))