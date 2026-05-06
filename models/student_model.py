from models.db import connect_db

def get_all_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return students

def add_student(student_no, name, course, year_level):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (student_no, name, course, year_level)
        VALUES (?, ?, ?, ?)
    """, (student_no, name, course, year_level))

    conn.commit()
    conn.close()