from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,TextAreaField
from wtforms.validators import DataRequired,Length

class jsr_ProjectForm(FlaskForm):
    projname = StringField('Project Name',validators=[DataRequired(), Length(min=2, max=60)])
    description=TextAreaField('Description',validators=[DataRequired()])
    submit = SubmitField('Submit')