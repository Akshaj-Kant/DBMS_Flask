from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.models import jsr_Skill
from dbms_flask.jsr_skills.forms import jsr_SkillForm
from flask_login import login_user,logout_user,login_required,current_user

jsr_skills=Blueprint('jsr_skills',__name__)

@jsr_skills.route("/addnew2",methods=['GET', 'POST'])
@login_required
def addnew2():
      
    form=jsr_SkillForm()
    if form.validate_on_submit():
        newrecord=jsr_Skill(user_id=current_user.get_id(),skill=form.skill.data)
        db.session.add(newrecord)
        db.session.commit()
        flash('Your Details have been added', 'success')
        return redirect(url_for('jsr_skills.view2'))
    return render_template('form_skills.html',title='Add Skills',form=form,legend='Add Skills')

@jsr_skills.route("/delrec2/<int:id>,<int:currentuserid>",methods=['GET', 'POST'])
@login_required
def delrec2(id,currentuserid):
    if currentuserid==current_user.get_id():
        delrecord=jsr_Skill.query.get_or_404(id)
        db.session.delete(delrecord)
        db.session.commit()
        flash('Your details has been deleted!', 'success')
        return redirect(url_for('jsr_skills.view2'))
    else:
        flash('Permision Denied. You can only delete your details!','danger')
        return redirect(url_for('jsr_skills.view2'))
    


@jsr_skills.route("/updaterec2/<int:id>,<int:currentuserid>", methods=['GET', 'POST'])
@login_required
def updaterec2(id,currentuserid):
    if currentuserid==current_user.get_id():
        newvalues=jsr_Skill.query.filter_by(id=id).first()
        form=jsr_SkillForm()

        if form.validate_on_submit():
            newvalues.skill=form.skill.data
            db.session.commit()
            flash('Your Details have been updated', 'success')
            return redirect(url_for('jsr_skills.view2'))
        elif request.method == 'GET':
            form.skill.data=newvalues.skill

        return render_template('form_skills.html',title='Edit Skills',form=form,legend='Edit Skills')
    else:
        flash('Permision Denied. You can only update your details!','danger')
        return redirect(url_for('jsr_skills.view2'))  

@jsr_skills.route("/view2")
@login_required
def view2():
    viewrecord=jsr_Skill.query.filter_by(user_id=current_user.get_id()).all()
    return render_template('view_skills.html',viewrecord=viewrecord)