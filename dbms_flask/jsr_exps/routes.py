from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.models import jsr_Exp
from dbms_flask.jsr_exps.forms import jsr_ExpForm
from flask_login import login_user,logout_user,login_required,current_user

jsr_exps=Blueprint('jsr_exps',__name__)

@jsr_exps.route("/addnew3",methods=['GET', 'POST'])
@login_required
def addnew3():
    form=jsr_ExpForm()
    if form.validate_on_submit():
        newrecord=jsr_Exp(user_id=current_user.get_id(),company=form.company.data,designation=form.designation.data,startyear=form.startyear.data,endyear=form.endyear.data)
        db.session.add(newrecord)
        db.session.commit()
        flash('Your Details have been added', 'success')
        return redirect(url_for('jsr_exps.view3'))
        
    return render_template('form_experience.html',form=form,title='Add Experience', legend='Add Experience')

@jsr_exps.route("/delrec3/<int:id>,<int:currentuserid>",methods=['GET', 'POST'])
@login_required
def delrec3(id,currentuserid):
    if currentuserid==current_user.get_id():
        delrecord=jsr_Exp.query.get_or_404(id)
        db.session.delete(delrecord)
        db.session.commit()
        flash('Your details has been deleted!', 'success')
        return redirect(url_for('jsr_exps.view3'))
    
    else:
        flash('Permision Denied. You can only delete your details!','danger')
        return redirect(url_for('jsr_exps.view3'))
    
@jsr_exps.route("/updaterec3/<int:id>,<int:currentuserid>", methods=['GET', 'POST'])
@login_required
def updaterec3(id,currentuserid):
    if currentuserid==current_user.get_id():
        newvalues=jsr_Exp.query.filter_by(id=id).first()
        form=jsr_ExpForm()

        if form.validate_on_submit():
            newvalues.company=form.company.data
            newvalues.designation=form.designation.data
            newvalues.startyear=form.startyear.data
            newvalues.endyear=form.endyear.data
            db.session.commit()
            flash('Your Details have been updated', 'success')
            return redirect(url_for('jsr_exps.view3'))
        elif request.method == 'GET':
            form.company.data=newvalues.company
            form.designation.data=newvalues.designation
            form.startyear.data=newvalues.startyear
            form.endyear.data=newvalues.endyear
        return render_template('form_experience.html',title='Edit Experience',form=form , legend='Edit Experience')
    else:
        flash('Permision Denied. You can only update your details!','danger')
        return redirect(url_for('jsr_exps.view3'))    

@jsr_exps.route("/view3")
@login_required
def view3():
    viewrecord=jsr_Exp.query.filter_by(user_id=current_user.get_id()).all()
    return render_template('view_exp.html',viewrecord=viewrecord)