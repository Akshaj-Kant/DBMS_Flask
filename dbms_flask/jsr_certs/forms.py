from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,TextAreaField
from wtforms.validators import DataRequired,Length


class jsr_CertForm(FlaskForm):
    certname = StringField('Certificate Name',validators=[DataRequired(), Length(min=2, max=60)])
    certurl =TextAreaField('Certification URL')
    
    submit = SubmitField('Submit')


