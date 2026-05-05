from flask import Flask, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("students.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_no TEXT NOT NULL,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            year_level TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    rows = ""
    for student in students:
        rows += f"""
        <tr>
            <td>{student[1]}</td>
            <td>{student[2]}</td>
            <td>{student[3]}</td>
            <td>{student[4]}</td>
        </tr>
        """

    return f"""
    <h1>Student Information Management System</h1>

    <form method="POST" action="/add">
        Student No: <input name="student_no" required><br><br>
        Name: <input name="name" required><br><br>
        Course: <input name="course" required><br><br>
        Year Level: <input name="year_level" required><br><br>
        <button type="submit">Add Student</button>
    </form>

    <h2>Student Records</h2>

    <table border="1" cellpadding="8">
        <tr>
            <th>Student No</th>
            <th>Name</th>
            <th>Course</th>
            <th>Year Level</th>
        </tr>
        {rows}
    </table>
    """

@app.route("/add", methods=["POST"])
def add_student():
    student_no = request.form["student_no"]
    name = request.form["name"]
    course = request.form["course"]
    year_level = request.form["year_level"]

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (student_no, name, course, year_level)
        VALUES (?, ?, ?, ?)
    """, (student_no, name, course, year_level))

    conn.commit()
    conn.close()

    return redirect("/")

create_table()

app.run(debug=True, port=8000)