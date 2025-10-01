from flask import Blueprint, request, render_template, redirect, url_for, flash
import os
from werkzeug.security import generate_password_hash, check_password_hash
from app.forms import *
from app.models import *
from flask_login import login_user, logout_user



auth = Blueprint("auth", __name__)



@auth.route("/", methods = ["GET", "POST"])
def register():
    form = RegisterForm()
    if request.method == 'POST':
        if form.validate_on_submit():

            if form.password.data != form.confirm_password.data:
                flash("Password IS Not Same", "danger")
                return redirect(url_for("auth.register"))
            
            if User.query.filter_by(email = form.email.data).first():
                flash("Email ALready Exists", "danger")
                return redirect(url_for("auth.register"))
            
            if len(form.password.data) < 8:
                flash("Password Must Be Greater Than 8 Digits", "danger")
                return redirect(url_for("auth.register"))
            
            hashed_password = generate_password_hash(form.password.data)
            user = User(
                username = form.username.data,
                email = form.email.data,
                password = hashed_password,
                role = form.role.data
            )
            db.session.add(user)
            db.session.commit()
            flash("User Were Created Successfully", "info")
            return redirect(url_for("auth.login"))
    form = RegisterForm()
    return render_template("register.html", form = form)




@auth.route("/login", methods = ["GET", "POST"])
def login():
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            user = User.query.filter_by(email = form.email.data).first()
            if user and check_password_hash(user.password, form.password.data):
                login_user(user)
                flash("Account Were Created Successfully", "info")
                return redirect(url_for("main.dashboard"))
            else:
                flash("Invalid Credentials", "info")
                return redirect(url_for("auth.login"))
        form = LoginForm()
    return render_template("login.html", form = form)




@auth.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
