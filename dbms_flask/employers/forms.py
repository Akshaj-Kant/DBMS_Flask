from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,IntegerField,EmailField
from wtforms.validators import DataRequired,Length,ValidationError,InputRequired


class EmployerForm(FlaskForm):
    companyname = StringField('Company Name',validators=[DataRequired(), Length(min=2, max=60)])
    contactno =IntegerField('Contact No',validators=[DataRequired()])
    city =StringField('City',validators=[DataRequired(), Length(min=2, max=60)])
    email =EmailField('Company Email',validators=[DataRequired()])
    industry =StringField('Industry',validators=[DataRequired(), Length(min=2, max=60)])
    submit = SubmitField('Submit')