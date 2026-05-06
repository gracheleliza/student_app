from flask import Flask
from models.db import create_tables
from controllers.auth_controller import auth_controller
from controllers.student_controller import student_controller

app = Flask(__name__)
app.secret_key = "simple-secret-key"

create_tables()

app.register_blueprint(auth_controller)
app.register_blueprint(student_controller)

app.run(debug=True, port=8000)