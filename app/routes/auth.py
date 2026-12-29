from flask import Blueprint, flash, render_template, request, redirect, url_for
from pydantic import BaseModel, ValidationError
from app.schemas.users import SchemaUserLogin


auth_bp: Blueprint = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        try:
            data_form: BaseModel = SchemaUserLogin.model_validate(
                request.form.to_dict()
            )
            
            list_user: dict[str, str] = {
                "login": "administrator",
                "password": "150423Yuri!"
            }
            
            if data_form.login == list_user["login"] and data_form.password == list_user["password"]:
                flash("Usuário autenticado com successo.", "success")
            else:
                flash("Usuário ou senha incorretos.", "danger")
            
            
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