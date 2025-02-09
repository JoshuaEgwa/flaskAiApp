import sys 
sys.dont_write_bytecode = True

from flask_wtf import Form
from wtforms import TextAreaField, SubmitField, validators, ValidationError

class createSpeechform(Form):
    prompt = TextAreaField("What would you like to me to say",  [validators.InputRequired("Please enter a prompt.")])
    submit = SubmitField("Generate Speech")
