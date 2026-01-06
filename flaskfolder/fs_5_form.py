from flask_wtf import FlaskForm  #html form template
from wtforms import StringField,PasswordField,SubmitField,BooleanField
from wtforms.validators import DataRequired,Length,Email,EqualTo
# DataRequired field cant be emty
# lenght define the length of the string
#email it is a validator 


class RegistrationForm(FlaskForm):
    username=StringField('Username',validators=[DataRequired(),Length(min=2,max=20)])  #passing the list of validitions
    # 'Username' lable
    email=StringField('Email',validators=[DataRequired(),Email()])  #'Email' is Label appera at the form page
    password=PasswordField('Password',validators=[DataRequired()])
    confirm_pass=PasswordField('Confirm Password',validators=[DataRequired(),EqualTo('password')])

    # create the submit button using the submit field
    submit=SubmitField('Sign Up')

 #login form   
class LoginForm(FlaskForm):
    email=StringField('Email',validators=[DataRequired(),Email()])  #'Email' is Label appera at the form page
    password=PasswordField('Password',validators=[DataRequired()])
    # cookie 
    remember_me=BooleanField('Remember Me')
    # create the submit button using the submit field
    submit=SubmitField('Login')
