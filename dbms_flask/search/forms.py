from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField, TextAreaField
from wtforms.validators import DataRequired,Length, ValidationError,InputRequired

class SearchForm(FlaskForm):
    skills = StringField('Skills',validators=[DataRequired()])
    submit = SubmitField('Search')

