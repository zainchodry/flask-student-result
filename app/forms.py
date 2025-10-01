from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, SubmitField, FloatField, SelectField
from wtforms.validators import DataRequired, Length, EqualTo



class RegisterForm(FlaskForm):
    username = StringField('Full Name', validators=[DataRequired()])
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField(
        'Confirm Password',
        validators=[DataRequired(), EqualTo('password', message='Passwords must match')]
    )
    role = SelectField(
        'Role',
        choices=[('student', 'Student'), ('teacher', 'Teacher'), ('admin', 'Admin')],
        default='student',
        validators=[DataRequired()]
    )
    submit = SubmitField('Register')




class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])

    submit = SubmitField('Login')



class StudentForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    roll_no = StringField("Roll No", validators=[DataRequired()])
    class_name = StringField("Class")
    submit = SubmitField("Add Student")

class SubjectForm(FlaskForm):
    name = StringField("Subject Name", validators=[DataRequired()])
    submit = SubmitField("Add Subject")

class MarkForm(FlaskForm):
    score = FloatField("Score", validators=[DataRequired()])
    submit = SubmitField("Save")
