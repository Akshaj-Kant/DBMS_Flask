from flask import Blueprint,render_template,request,flash,url_for,redirect
from flask_login import login_required,current_user
from dbms_flask import db
#from flask_mail import Message
#from dbms_flask import mail

main=Blueprint('main',__name__)


@main.route("/")
@main.route("/home")
def home():
    #return redirect(url_for('users.login'))
    return render_template('home.html')
