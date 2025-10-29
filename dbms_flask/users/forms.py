from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,BooleanField,RadioField,EmailField
from wtforms.validators import DataRequired,Length,EqualTo, ValidationError,InputRequired
from dbms_flask.models import User

class RegistrationForm(FlaskForm):
    name = StringField('Name',validators=[DataRequired(), Length(min=2, max=50)])
    email = EmailField('Email',validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, max=10)])
    confirm_password = PasswordField('Confirm Password',validators=[DataRequired(), EqualTo('password')])
    usertype = RadioField('Select One',choices=[('1','Job Seeker'),('2','Employer')],validators=[InputRequired()])
    submit = SubmitField('Sign Up')


        
    def validate_email(self,email):
        user=User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('That email is taken. Please choose a different one.')

        

class LoginForm(FlaskForm):
    email = EmailField('Email',validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')


class ChangepwdForm(FlaskForm):
    oldpassword = PasswordField('Enter Old Password', validators=[DataRequired()])
    password = PasswordField('New Password', validators=[DataRequired(), Length(min=6, max=10)])
    confirm_password = PasswordField('Confirm New Password',validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Submit')

class RequestResetForm(FlaskForm):
    email = EmailField('Email',validators=[DataRequired()])
    submit = SubmitField('Request Password Reset')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is None:
            raise ValidationError('There is no account with that email. You must register first.')

class ResetPasswordForm(FlaskForm):
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password',validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Reset Password')
