from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,IntegerField,BooleanField,TextAreaField,SelectField
from wtforms.validators import DataRequired,Length



class JobOpeningForm(FlaskForm):
    skills = TextAreaField('Skills Required',validators=[DataRequired()])
    title=StringField('Job Title',validators=[DataRequired()])
    description=TextAreaField('Description',validators=[DataRequired()])
    numopening=IntegerField('No. of Openings')
    totalexp=SelectField('Total Experience',choices=[('Fresher','Fresher'),('1','1'),('2','2'),(
        '3','3'),('4','4'),('5','5'),('5-10','5-10'),('10-15','10-15'),
        ('15+','15+')])
    status_add =BooleanField('Status(Open/Close)',default=True,render_kw={"disabled": True})
    status =BooleanField('Status(Open/Close)')
    submit = SubmitField('Submit')

