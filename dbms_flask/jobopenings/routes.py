from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.models import JobOpening,Employer
from dbms_flask.jobopenings.forms import JobOpeningForm
from flask_login import login_user,logout_user,login_required,current_user

jobopenings=Blueprint('jobopenings',__name__)

@jobopenings.route("/addnew6", methods=['GET', 'POST'])
@login_required
def addnew6():
    viewrecord=Employer.query.filter_by(user_id=current_user.get_id()).first()
    #flash(viewrecord)
    if viewrecord:
        form=JobOpeningForm()
        if form.validate_on_submit():

            status=1
            newrecord=JobOpening(user_id=current_user.get_id(),skills=form.skills.data,title=form.title.data,description=form.description.data,numopening=form.numopening.data,totalexp=form.totalexp.data,status=status)
            db.session.add(newrecord)
            db.session.commit()
            flash('Your Details have been added', 'success')
            return redirect(url_for('jobopenings.view6'))
    else:
        flash('Please enter company details first','danger')
        return redirect(url_for('employers.addnew5'))
    return render_template('form_jobopenings.html',title='Edit Job',form=form,legend='Post Job')


@jobopenings.route("/view6")
@login_required
def view6():
    viewrecord=JobOpening.query.filter_by(user_id=current_user.get_id()).all()
    
    return render_template('view_jobopenings.html',viewrecord=viewrecord)


@jobopenings.route("/delrec6/<int:id>,<int:currentuserid>",methods=['GET', 'POST'])
@login_required
def delrec6(id,currentuserid):
    if currentuserid==current_user.get_id():
        delrecord=JobOpening.query.get_or_404(id)
        db.session.delete(delrecord)
        db.session.commit()
        flash('Your details has been deleted!', 'success')
        return redirect(url_for('jobopenings.view6'))
    else:
        flash('Permision Denied. You can only delete your details!','danger')
        return redirect(url_for('jobopenings.view6'))  
    
@jobopenings.route("/updaterec6/<int:id>,<int:currentuserid>", methods=['GET', 'POST'])
@login_required
def updaterec6(id,currentuserid):
  
    #flash(currentuserid)
    #flash(current_user.get_id())
    #check if job is posted by currentuser select * from jobopening where user_id=currentuserid and id=id
    if currentuserid==current_user.get_id():
        #newvalues=JobOpening.query.filter_by(id=id).first()
        newvalues=JobOpening.query.filter_by(id=id,user_id=currentuserid).first()
        form=JobOpeningForm()
        if newvalues:
            if form.validate_on_submit():
                newvalues.skills=form.skills.data
                newvalues.title=form.title.data
                newvalues.description=form.description.data
                newvalues.numopening=form.numopening.data
                newvalues.totalexp=form.totalexp.data
                newvalues.status=form.status.data
                db.session.commit()
                flash('Your Details have been updated', 'success')
                return redirect(url_for('jobopenings.view6'))
            elif request.method == 'GET':
                form.skills.data=newvalues.skills
                form.title.data=newvalues.title
                form.description.data=newvalues.description
                form.numopening.data=newvalues.numopening
                form.totalexp.data=newvalues.totalexp
                form.status.data=newvalues.status
                return render_template('form_jobopenings.html',editmode=1,title='Edit Job',form=form,legend='Edit Job')
            flash('Permision Denied. You can only update your details!','danger')
            return redirect(url_for('jobopenings.view6'))  
        else:
            flash('Permision Denied. You can only update your details!','danger')
            return redirect(url_for('jobopenings.view6'))  
        
