from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.models import JobSeeker,JobOpening,JobApplicant,Employer
from dbms_flask.jobseekers.forms import JobSeekerForm
from flask_login import login_user,logout_user,login_required,current_user

jobseekers=Blueprint('jobseekers',__name__)


@jobseekers.route("/addnew1", methods=['GET', 'POST'])
@login_required
def addnew1():

    form=JobSeekerForm()
    if form.validate_on_submit():
        newrecord=JobSeeker(user_id=current_user.get_id(),fullname=form.fullname.data,gender=form.gender.data,contactno=form.contactno.data,city=form.city.data,dob=form.dob.data,
                            college=form.college.data,qualification=form.qualification.data,totalexp=form.totalexp.data,profession=form.profession.data)
        db.session.add(newrecord)
        db.session.commit()
        flash('Your Details have been added', 'success')
        return redirect(url_for('jobseekers.view1'))

    return render_template('form_jobseeker.html',title='Add Personal Details',form=form,legend='Add Personal Details')


@jobseekers.route("/updaterec1/<int:id>", methods=['GET', 'POST'])
@login_required
def updaterec1(id): 

    newvalues=JobSeeker.query.filter_by(user_id=current_user.get_id()).first()
    form=JobSeekerForm()

    if form.validate_on_submit():
        newvalues.fullname=form.fullname.data
        newvalues.gender=form.gender.data
        newvalues.contactno=form.contactno.data
        newvalues.city= form.city.data
        newvalues.dob=form.dob.data
        newvalues.college=form.college.data
        newvalues.qualification= form.qualification.data
        newvalues.totalexp= form.totalexp.data
        newvalues.profession=form.profession.data
        
        db.session.commit()
        flash('Your Details have been updated', 'success')
        return redirect(url_for('jobseekers.view1'))
    elif request.method == 'GET':
        form.fullname.data=newvalues.fullname
        form.gender.data=newvalues.gender
        form.contactno.data=newvalues.contactno
        form.city.data=newvalues.city
        form.dob.data=newvalues.dob
        form.college.data=newvalues.college
        form.qualification.data=newvalues.qualification
        form.totalexp.data=newvalues.totalexp
        form.profession.data=newvalues.profession
        

    return render_template('form_jobseeker.html',title='Edit Personal Details',form=form,legend='Edit Personal Details')

@jobseekers.route("/view1")
@login_required
def view1():
    viewrecord=JobSeeker.query.filter_by(user_id=current_user.get_id()).first()
    return render_template('view_jobseeker.html',viewrecord=viewrecord)





