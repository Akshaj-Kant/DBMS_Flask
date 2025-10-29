from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,TextAreaField,IntegerField,DateField,SelectField
from wtforms.validators import DataRequired,Length


class JobSeekerForm(FlaskForm):
    fullname = StringField('Full Name',validators=[DataRequired(), Length(min=2, max=60)])
    gender =SelectField('Gender',choices=[('1','Male'),('2','Female'),('3','Rather Not Say')])
    contactno =IntegerField('Contact No',validators=[DataRequired()])
    city =StringField('City',validators=[DataRequired(), Length(min=2, max=60)])
    dob =DateField('DOB',validators=[DataRequired()])
    college =StringField('College',validators=[DataRequired(), Length(min=2, max=60)])
    qualification=SelectField('Qualification',choices=[('B.Sc','B.Sc'),('B.Com','B.Com'),('B.A','B.A'),(
        'M.Sc','M.Sc'),('M.Com','M.Com'),('M.A','M.A'),('B.E','B.E'),('M.E','M.E'),
        ('Any Graduate','Any Graduate'),('Any Post Graduate','Any Post Graduate')])
    totalexp=SelectField('Total Experience',choices=[('Fresher','Fresher'),('1','1'),('2','2'),(
        '3','3'),('4','4'),('5','5'),('5-10','5-10'),('10-15','10-15'),
        ('15+','15+')])
    
    profession =StringField('Profession')
    submit = SubmitField('Submit')