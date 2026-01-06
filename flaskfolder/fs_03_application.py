from flask import Flask,render_template,flash,redirect, url_for
from fs_03_loginlogout import RegistrationForm,LoginForm,Email
app=Flask(__name__)

app.config['SECRET_KEY']='11d4a3b216ea1922cd8e1b926bce501a'

@app.route("/")
def Home():
    return render_template("fs_02_temphome.html")

@app.route("/register",methods=['GET','POST'])
def Resgister():
    form=RegistrationForm()
    if form.validate_on_submit():
        flash(f'Account Created for {form.username.data}','success')
        return redirect(url_for('Home'))
    return render_template('fs_03_register.html',title='Register',form=form)

@app.route("/login")
def Login():
    form=LoginForm()
    return render_template('fs_03_login.html',title='Register',form=form)




if __name__=="__main__":
    app.run(debug=1)