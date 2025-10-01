from flask import Blueprint, render_template, redirect, url_for, flash, request, send_file
from flask_login import login_user, logout_user, login_required, current_user
from app.extenshions import db
from app.models import User, Student, Subject, Mark
from app.forms import LoginForm, StudentForm, SubjectForm
from app.utils import *

bp = Blueprint("main", __name__)


@bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "teacher":
        students = Student.query.all()
        return render_template("dashboard.html", students=students)
    elif current_user.role == "student" and current_user.student:
        return redirect(url_for("main.student_report", id=current_user.student.id))
    else:
        flash("Unauthorized role or missing student record", "danger")
        return redirect(url_for("auth.logout"))




@bp.route("/students", methods=["GET", "POST"])
@login_required
def students():
    if current_user.role != "teacher":
        return redirect(url_for("main.dashboard"))

    form = StudentForm()
    if form.validate_on_submit():
        s = Student(
            name=form.name.data,
            roll_no=form.roll_no.data,
            class_name=form.class_name.data
        )
        db.session.add(s)
        db.session.commit()
        flash("Student added!", "success")
        return redirect(url_for("main.students"))

    students = Student.query.all()
    return render_template("students.html", form=form, students=students)


@bp.route("/subjects", methods=["GET", "POST"])
@login_required
def subjects():
    if current_user.role != "teacher":
        return redirect(url_for("main.dashboard"))

    form = SubjectForm()
    if form.validate_on_submit():
        sub = Subject(name=form.name.data)
        db.session.add(sub)
        db.session.commit()
        flash("Subject added!", "success")
        return redirect(url_for("main.subjects"))

    subs = Subject.query.all()
    return render_template("subjects.html", form=form, subjects=subs)


@bp.route("/marks/<int:student_id>", methods=["GET", "POST"])
@login_required
def marks(student_id):
    if current_user.role != "teacher":
        return redirect(url_for("main.dashboard"))

    student = Student.query.get_or_404(student_id)
    subs = Subject.query.all()

    if request.method == "POST":
        for sub in subs:
            score = request.form.get(str(sub.id))
            if score:
                mark = Mark.query.filter_by(student_id=student.id, subject_id=sub.id).first()
                if not mark:
                    mark = Mark(student_id=student.id, subject_id=sub.id, score=float(score))
                else:
                    mark.score = float(score)
                db.session.add(mark)
        db.session.commit()
        flash("Marks updated!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template("marks.html", student=student, subjects=subs)


@bp.route("/report/<int:id>")
@login_required
def student_report(id):
    student = Student.query.get_or_404(id)
    generate_report(student, "report.pdf")
    return send_file("report.pdf", as_attachment=True)
