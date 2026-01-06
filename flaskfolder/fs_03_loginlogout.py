from flask import Flask,render_template
from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,BooleanField
from wtforms.validators import DataRequired,Length,Email,EqualTo


class RegistrationForm(FlaskForm):
    username=StringField("Username",validators=[DataRequired(),Length(min=1,max=20)])
    # DataRequired() the field cant be empty 
    # Lenght specifiesthe min nd the max size of the name
    email=StringField("Email",validators=[DataRequired(),Email()])
    password=PasswordField("Password",validators=[DataRequired()])
    confirm=PasswordField("Confirm Password",validators=[DataRequired(),EqualTo('password')])
    
    # submit
    submit=SubmitField("Sign Up")

class LoginForm(FlaskForm):
    email=StringField("Email",validators=[DataRequired(),Email()])
    password=PasswordField("Password",validators=[DataRequired()])
    remember=BooleanField("Remember Me")
    # submit
    submit=SubmitField("Login")    



