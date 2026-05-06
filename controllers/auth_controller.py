from flask import Blueprint, render_template, request, redirect, session
from models.user_model import get_user_by_credentials

auth_controller = Blueprint("auth_controller", __name__)

@auth_controller.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = get_user_by_credentials(username, password)

        if user:
            session["user"] = username
            return redirect("/")
        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)

@auth_controller.route("/logout")
def logout():
    session.clear()
    return redirect("/login")