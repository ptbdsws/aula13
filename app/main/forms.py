import os
import sys
from threading import Thread
from flask import Flask
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, BooleanField
from wtforms.validators import DataRequired

class NameForm(FlaskForm):
    name = StringField('Qual é o seu nome?', validators=[DataRequired()])
    email = StringField("Qual é o seu email (Envio de notficação do novo usuário)?", validators=[DataRequired()])
    submit = SubmitField('Submit')