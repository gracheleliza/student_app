from flask import Blueprint, render_template, request, redirect, session
from models.student_model import get_all_students, add_student

student_controller = Blueprint("student_controller", __name__)

@student_controller.route("/")
def index():
    if "user" not in session:
        return redirect("/login")

    students = get_all_students()

    return render_template(
        "index.html",
        students=students,
        username=session["user"]
    )

@student_controller.route("/add", methods=["POST"])
def add():
    if "user" not in session:
        return redirect("/login")

    student_no = request.form["student_no"]
    name = request.form["name"]
    course = request.form["course"]
    year_level = request.form["year_level"]

    add_student(student_no, name, course, year_level)

    return redirect("/")