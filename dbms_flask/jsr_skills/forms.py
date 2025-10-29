from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField, TextAreaField
from wtforms.validators import DataRequired,Length, ValidationError,InputRequired


class jsr_SkillForm(FlaskForm):
    skill = TextAreaField('Skill Name',validators=[DataRequired()])
    submit = SubmitField('Submit')
