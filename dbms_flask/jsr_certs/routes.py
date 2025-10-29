from flask import render_template, request, redirect,url_for,flash,Blueprint,current_app
#from datetime import datetime
from dbms_flask import db
from flask_login import login_user
from dbms_flask.models import jsr_Cert
from dbms_flask.jsr_certs.forms import jsr_CertForm
from flask_login import login_user,logout_user,login_required,current_user

jsr_certs=Blueprint('jsr_certs',__name__)
@jsr_certs.route("/addnew4",methods=['GET', 'POST'])
@login_required
def addnew4():
    form=jsr_CertForm()
    if form.validate_on_submit():
        newrecord=jsr_Cert(user_id=current_user.get_id(),certname=form.certname.data,certurl=form.certurl.data)
        db.session.add(newrecord)
        db.session.commit()
        flash('Your Details have been added', 'success')
        return redirect(url_for('jsr_certs.view4'))
    return render_template('form_certification.html',form=form)

@jsr_certs.route("/delrec4/<int:id>,<int:currentuserid>",methods=['GET', 'POST'])
@login_required
def delrec4(id,currentuserid):
    if currentuserid==current_user.get_id():
        delrecord=jsr_Cert.query.get_or_404(id)
        db.session.delete(delrecord)
        db.session.commit()
        flash('Your details has been deleted!', 'success')
        return redirect(url_for('jsr_certs.view4'))
    else:
        flash('Permision Denied. You can only delete your details!','danger')
        return redirect(url_for('jsr_certs.view4'))

@jsr_certs.route("/updaterec4/<int:id>,<int:currentuserid>", methods=['GET', 'POST'])
@login_required
def updaterec4(id,currentuserid):
    if currentuserid==current_user.get_id():


        newvalues=jsr_Cert.query.filter_by(id=id).first()
        form=jsr_CertForm()

        if form.validate_on_submit():
            newvalues.certname=form.certname.data
            newvalues.certurl=form.certurl.data
            db.session.commit()
            flash('Your Details have been updated', 'success')
            return redirect(url_for('jsr_certs.view4'))
        elif request.method == 'GET':
            form.certname.data=newvalues.certname
            form.certurl.data=newvalues.certurl
        return render_template('form_certification.html',title='Add Details',form=form)
    else:
        flash('Permision Denied. You can only update your details!','danger')
        return redirect(url_for('jsr_certs.view4'))
      
@jsr_certs.route("/view4")
@login_required
def view4():
    viewrecord=jsr_Cert.query.filter_by(user_id=current_user.get_id()).all()
    return render_template('view_cert.html',viewrecord=viewrecord)