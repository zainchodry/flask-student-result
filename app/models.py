from app.extenshions import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(128))
    role = db.Column(db.String(20), default="student")

    student = db.relationship("Student", backref="user", uselist=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    roll_no = db.Column(db.String(64), unique=True, nullable=False)
    class_name = db.Column(db.String(64))
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    marks = db.relationship("Mark", backref="student", lazy="dynamic")

    def total_marks(self):
        return sum([m.score for m in self.marks])

    def max_total(self):
        return sum([m.max_score for m in self.marks])

    def percentage(self):
        max_t = self.max_total()
        if max_t == 0:
            return 0
        return (self.total_marks() / max_t) * 100

    def grade(self):
        p = self.percentage()
        if p >= 90:
            return "A+"
        if p >= 80:
            return "A"
        if p >= 70:
            return "B+"
        if p >= 60:
            return "B"
        if p >= 50:
            return "C"
        return "F"

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    marks = db.relationship("Mark", backref="subject", lazy="dynamic")

class Mark(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"))
    subject_id = db.Column(db.Integer, db.ForeignKey("subject.id"))
    score = db.Column(db.Float, nullable=False)
    max_score = db.Column(db.Float, default=100.0)

    __table_args__ = (db.UniqueConstraint("student_id", "subject_id", name="_student_subject_uc"),)
