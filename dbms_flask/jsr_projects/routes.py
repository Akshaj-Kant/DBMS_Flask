from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.models import jsr_Project
from dbms_flask.jsr_projects.forms import jsr_ProjectForm
from flask_login import login_user,logout_user,login_required,current_user

jsr_projects=Blueprint('jsr_projects',__name__)

@jsr_projects.route("/view7",methods=['GET', 'POST'])
@login_required
def view7():
    viewrecord=jsr_Project.query.filter_by(user_id=current_user.get_id()).all()
    return render_template('view_project.html',viewrecord=viewrecord)


@jsr_projects.route("/addnew7",methods=['GET', 'POST'])
@login_required
def addnew7():
      
    form=jsr_ProjectForm()
    if form.validate_on_submit():
        newrecord=jsr_Project(user_id=current_user.get_id(),projname=form.projname.data,description=form.description.data)
        db.session.add(newrecord)
        db.session.commit()
        flash('Your Details have been added', 'success')
        return redirect(url_for('jsr_projects.view7'))
    return render_template('form_projects.html',title='Add Projects',form=form,legend='Add Projects')


@jsr_projects.route("/delrec7/<int:id>,<int:currentuserid>",methods=['GET', 'POST'])
@login_required
def delrec7(id,currentuserid):
    if currentuserid==current_user.get_id():
        delrecord=jsr_Project.query.get_or_404(id)
        db.session.delete(delrecord)
        db.session.commit()
        flash('Your details has been deleted!', 'success')
        return redirect(url_for('jsr_projects.view7'))
    else:
        flash('Permision Denied. You can only delete your details!','danger')
        return redirect(url_for('jsr_projects.view7'))
    

@jsr_projects.route("/updaterec7/<int:id>,<int:currentuserid>", methods=['GET', 'POST'])
@login_required
def updaterec7(id,currentuserid):

    if currentuserid==current_user.get_id():

        newvalues=jsr_Project.query.filter_by(id=id).first()
        form=jsr_ProjectForm()

        if form.validate_on_submit():
            newvalues.projname=form.projname.data
            newvalues.description=form.description.data
            db.session.commit()
            flash('Your Details have been updated', 'success')
            return redirect(url_for('jsr_projects.view7'))
        elif request.method == 'GET':
            form.projname.data=newvalues.projname
            form.description.data=newvalues.description
        return render_template('form_projects.html',title='Add Details',form=form)
    else:
        flash('Permision Denied. You can only update your details!','danger')
        return redirect(url_for('jsr_projects.view7'))