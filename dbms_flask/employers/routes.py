from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.employers.forms import EmployerForm
from dbms_flask.models import Employer
from flask_login import login_user,logout_user,login_required,current_user

employers=Blueprint('employers',__name__)

@employers.route("/addnew5", methods=['GET', 'POST'])
@login_required
def addnew5():
    form=EmployerForm()
    if form.validate_on_submit():
        newrecord=Employer(user_id=current_user.get_id(),companyname=form.companyname.data,contactno=form.contactno.data,city=form.city.data,email=form.email.data,industry=form.industry.data)
        db.session.add(newrecord)
        db.session.commit()
        flash('Your Details have been added', 'success')
        return redirect(url_for('employers.view5'))

    return render_template('form_employer.html',title='Add Employer Details',form=form,legend='Add Employer Details')

@employers.route("/view5", methods=['GET', 'POST'])
@login_required
def view5():
    viewrecord=Employer.query.filter_by(user_id=current_user.get_id()).first()
    
    return render_template('view_employerdetails.html',viewrecord=viewrecord)


@employers.route("/updaterec5/<int:id>,<int:currentuserid>", methods=['GET', 'POST'])
@login_required
def updaterec5(id,currentuserid):
    if currentuserid==current_user.get_id():
        newvalues=Employer.query.filter_by(id=id).first()
        form=EmployerForm()

        if form.validate_on_submit():
            newvalues.companyname=form.companyname.data
            newvalues.contactno=form.contactno.data
            newvalues.email=form.email.data
            newvalues.city=form.city.data
            newvalues.industry=form.industry.data
            db.session.commit()
            flash('Your Details have been updated', 'success')
            return redirect(url_for('employers.view5'))
        elif request.method == 'GET':
            form.companyname.data=newvalues.companyname
            form.contactno.data=newvalues.contactno
            form.email.data=newvalues.email
            form.city.data=newvalues.city
            form.industry.data=newvalues.industry
        return render_template('form_employer.html',title='Edit Employer Details',form=form,legend='Edit Employer Details')
    else:
        flash('Permision Denied. You can only update your details!','danger')
        return redirect(url_for('employers.view5'))  

