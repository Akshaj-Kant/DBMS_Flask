from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.validators import DataRequired,Length,ValidationError,InputRequired

class jsr_ExpForm(FlaskForm):
    company = StringField('Company',validators=[DataRequired(), Length(min=2, max=60)])
    designation=StringField('Designation',validators=[DataRequired()])
    startyear =StringField('Start Year')
    endyear =StringField('End Year')
    submit = SubmitField('Submit')
