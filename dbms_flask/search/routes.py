from flask import Blueprint,render_template,request,flash
from dbms_flask.models import JobSeeker,Employer,jsr_Cert,jsr_Skill,jsr_Exp,JobOpening,JobApplicant,User,jsr_Project
from flask_login import login_required,current_user
from dbms_flask import db
from dbms_flask.search.forms import SearchForm
search=Blueprint('search',__name__)



@search.route("/search_jsr")
@login_required
def search_jsr():
    #Left Outer Join
    viewrecord = db.session.query(User, JobSeeker) \
    .filter_by(usertype = 1) \
    .outerjoin(JobSeeker, User.id == JobSeeker.user_id) \
    .all()
  
    return render_template('search_alljobseekers.html',viewrecord=viewrecord)

@search.route("/search_emp")
@login_required
def search_emp():
    viewrecord=Employer.query.all()
    #viewrecord1=db.session.query(Employer,JobOpening).outerjoin(JobOpening,Employer.user_id==JobOpening.user_id).group_by(Employer.companyname).all()
    viewrecord1 = db.session.query(Employer, db.func.count(JobOpening.id), db.func.sum(JobOpening.numopening)).outerjoin(JobOpening, JobOpening.user_id == Employer.user_id).group_by(Employer.companyname)
    #flash(viewrecord1)
    return render_template('search_employers.html',viewrecord1=viewrecord1)


@search.route("/view_jsr/<int:id>",methods=['GET', 'POST'])
@login_required
def view_jsr(id):
    userrow=User.query.filter_by(id=id).first()
    jobseeker=JobSeeker.query.filter_by(user_id=id).first()
    jobskills=jsr_Skill.query.filter_by(user_id=id).all()
    jobexp=jsr_Exp.query.filter_by(user_id=id).all()
    jobcert=jsr_Cert.query.filter_by(user_id=id).all()
    jobproj=jsr_Project.query.filter_by(user_id=id).all()
    return render_template('search_jobseeker.html',jobseeker=jobseeker,jobskills=jobskills,jobexp=jobexp,jobcert=jobcert,userrow=userrow,jobproj=jobproj)

@search.route("/view_emp/<int:id>",methods=['GET', 'POST'])
@login_required
def view_emp(id):
    viewrecord=JobOpening.query.filter_by(user_id=id).all()
    return render_template('search_alljobs.html',viewrecord=viewrecord)
    

@search.route("/search_jobs",methods=['GET', 'POST'])
@login_required 
def search_jobs():
    form=SearchForm()

    if form.validate_on_submit():
       viewrecord=JobOpening.query.filter(JobOpening.skills.contains(form.skills.data)).all()
       #flash(viewrecord)
       return render_template('search_alljobs.html',viewrecord=viewrecord)
    return render_template('search_jobsform.html',form=form)



@search.route("/jobdesc/<int:id>",methods=['GET', 'POST'])
@login_required
def jobdesc(id):
    
    viewrecord=db.session.query(Employer,JobOpening).outerjoin(JobOpening,Employer.user_id==JobOpening.user_id).filter_by(id=id).all()  
    return render_template('search_job.html',viewrecord=viewrecord)