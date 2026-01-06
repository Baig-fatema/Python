from flask import Flask,render_template,url_for,flash,redirect
from fs_5_form import RegistrationForm,LoginForm
# importing the froms from another python class
app=Flask(__name__)
app.config['SECRET_KEY']='336da03fc9a52b301e878b36d67fc4ac'

posts=[
    {
        'author':"corey Schamer",
        'title':'Blog Post',
        'content':'First Content Post',
        'date_posted':'May 2,2005'
    },
    {
        'author':"Jhon Deo",
        'title':'Blog Post 2',
        'content':'Second Content Post',
        'date_posted':'April 2,2005'
    }
]
@app.route("/")
def home():
    return render_template('home.html',posts=posts) #,title='home'
# passing the template to website

@app.route("/about")
def about():
    return render_template('about.html',title='about')
# regitration form
@app.route("/register",methods=["GET","POST"])
def register():
    form=RegistrationForm()
    if form.validate_on_submit():
        flash(f'Account created for {form.username.data}!')
        return redirect(url_for('home'))
    return render_template('registration.html',form=form)
# login 
@app.route("/login")
def login():
    form=LoginForm()
    return render_template('login.html',form=form)

if __name__=="__main__":
    app.run(debug=1)