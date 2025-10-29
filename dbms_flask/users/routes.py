from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db, bcrypt,mail
from flask_login import login_user
from flask_mail import Message
from dbms_flask import mail
from dbms_flask.models import User,Employer,JobSeeker
from dbms_flask.users.forms import RegistrationForm,LoginForm,ChangepwdForm,RequestResetForm,ResetPasswordForm
from flask_login import login_user,logout_user,login_required,current_user


users=Blueprint('users',__name__)

@users.route("/register", methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        logout_user()    
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password=bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(name=form.name.data, email=form.email.data, password=hashed_password,usertype=form.usertype.data)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created! You are now able to log in', 'success')
        return redirect(url_for('users.login'))
    return render_template('form_register.html', title='Register', form=form)
    

@users.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        logout_user()

    form = LoginForm()
 
    if form.validate_on_submit():
        user=User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password,form.password.data):
            login_user(user,remember=form.remember.data)
            if user.usertype==1:
                jobseeker=JobSeeker.query.filter_by(user_id=current_user.get_id()).first()
                if jobseeker:
                    return redirect(url_for('jobseekers.view1'))
                else:
                    return redirect(url_for('jobseekers.addnew1'))
            else:
                emp=Employer.query.filter_by(user_id=current_user.get_id()).first()
                if emp:
                    return redirect(url_for('employers.view5'))
                else:
                    return redirect(url_for('employers.addnew5'))
        else:
           flash('Login Unsuccessful. Please check email and password', 'danger')

    return render_template('form_login.html', title='Login', form=form)



@users.route("/account")
@login_required
def account():

    return render_template('account.html')

@users.route("/changepwd", methods=['GET', 'POST'])
@login_required
def changepwd():
    form=ChangepwdForm()
    if form.validate_on_submit():
        user=User.query.filter_by(id=current_user.get_id()).first()
        if user and bcrypt.check_password_hash(user.password,form.oldpassword.data):
            
            hashed_password=bcrypt.generate_password_hash(form.password.data).decode('utf-8')
            user.password=hashed_password
           
            db.session.commit()
            flash('Your password has been changed successfully','success')
            logout_user()
            return redirect(url_for('users.login'))
     
        else:
            flash('Incorrect Password entered. Please re-enter.','danger')    
        
    return render_template('changepwd.html',form=form)



@users.route("/delaccount",methods=['POST'])
@login_required
def delaccount():

    user=User.query.get_or_404(current_user.get_id())
    db.session.delete(user)
    db.session.commit()
    flash('Your account has been deleted!', 'success')
    return redirect(url_for('main.home'))
    


@users.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('users.login'))



@users.route("/reset_password", methods=['GET', 'POST'])
def reset_request():
    if current_user.is_authenticated:
        logout_user()
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        send_reset_email(user)
        flash('An email has been sent with instructions to reset your password.', 'info')
        return redirect(url_for('users.login'))
    return render_template('reset_request.html', title='Reset Password', form=form)


@users.route("/reset_password/<token>", methods=['GET', 'POST'])
def reset_token(token):
    if current_user.is_authenticated:
        logout_user()
    user = User.verify_reset_token(token)
    if user is None:
        flash('That is an invalid or expired token', 'warning')
        return redirect(url_for('users.reset_request'))
    form = ResetPasswordForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user.password = hashed_password
        db.session.commit()
        flash('Your password has been updated! You are now able to log in', 'success')
        return redirect(url_for('users.login'))
    return render_template('reset_token.html', title='Reset Password', form=form)


def send_reset_email(user):
    token = user.get_reset_token()
    #flash(token)
    msg = Message('Password Reset Request',
                  sender='noreply@demo.com',
                  recipients=[user.email])
    msg.body = f'''To reset your password, click the following link:
{url_for('users.reset_token', token=token, _external=True)}

If you did not make this request then please ignore this email.
'''
    mail.send(msg)

@users.route("/send_email/<email>,<id>", methods=['GET', 'POST'])
def send_email(email,id):
    msg = Message('Job selection',
                  sender='noreply@demo.com',
                  recipients=[email])
    msg.body = f'''You have been contacted for a job opening. Click on the link below to contact:
{url_for('search.jobdesc',id=id, _external=True)}


'''
    mail.send(msg)
    flash('Mail has been sent','success')
    return redirect(url_for('main.home'))
