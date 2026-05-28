from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), unique=True)

    password = db.Column(db.String(100))

class UserPlan(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    exam_name = db.Column(db.String(100))

    subjects = db.Column(db.Text)

    exam_date = db.Column(db.String(20))

    study_hours = db.Column(db.Integer)

    weak_subjects = db.Column(db.Text)