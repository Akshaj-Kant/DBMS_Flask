from flask import Blueprint,render_template,request,flash,redirect,url_for
from dbms_flask.models import JobApplicant,JobSeeker,User,Employer,JobOpening
from flask_login import login_required,current_user
from dbms_flask import db

jobapplicants=Blueprint('jobapplicants',__name__)

@jobapplicants.route("/addnew8/<int:id>",methods=['GET', 'POST'])
@login_required 
def addnew8(id):
    
    viewrecord=JobApplicant.query.filter_by(job_id=id,user_id=current_user.get_id()).all()

    if viewrecord:
        flash('You have already applied for this job','danger')
    else:
        newrecord=JobApplicant(job_id=id,user_id=current_user.get_id())
        db.session.add(newrecord)
        db.session.commit()
        flash('Applied for job successfully','success')
    return render_template('home.html')

@jobapplicants.route("/viewapplicants/<int:id>,<int:currentuserid>",methods=['GET', 'POST'])
@login_required     
def viewapplicants(id,currentuserid):
    #flash(currentuserid)
    #flash(current_user.get_id())
    if currentuserid==current_user.get_id():
        viewrecord=db.session.query(User,JobApplicant).outerjoin(JobApplicant,User.id==JobApplicant.user_id).filter_by(job_id=id).all()  
        return render_template('view_applicants.html',viewrecord=viewrecord)
    else:
        flash('Permision Denied. You can only view your details!','danger')
        return redirect(url_for('jobapplicants.viewapplicants',id=id,currentuserid=currentuserid))  

@jobapplicants.route("/view8")
@login_required
def view8():
    #Inner Join using 3 tables
    viewrecord = db.session.query(JobApplicant.id,JobOpening,Employer.companyname,Employer.email).\
        filter_by(user_id = current_user.get_id()).join(JobOpening,JobApplicant.job_id==JobOpening.id).\
            join(Employer, JobOpening.user_id == Employer.user_id).all()
     
    #flash(current_user.get_id())
    #flash(viewrecord)
    return render_template('view_appliedjobs.html',viewrecord=viewrecord)


@jobapplicants.route("/delrec8/<int:id>",methods=['GET', 'POST'])
@login_required
def delrec8(id):
    delrecord=JobApplicant.query.get_or_404(id)
    db.session.delete(delrecord)
    db.session.commit()
    flash('Your details has been deleted!', 'success')
    return redirect(url_for('jobapplicants.view8'))