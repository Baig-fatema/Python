# Templates in python
from flask import Flask
from flask import render_template
app=Flask(__name__)

postdict=[
    {
        'author':'Jhon Deo',
        'title':'balck days',
        'content':'first Page content',
        'date_posted':'Agust 13 2024'
    },
    {
        'author':'FAtema Baig',
        'title':'Fairy days',
        'content':'second Page content',
        'date_posted':'Agust 13 2024'
    }
]

@app.route("/")
@app.route("/home")
def Home():
    # return "<h2>This is the Home Page</h2>"
    # return render_template("fs_02_temphome.html")
    return render_template("fs_02_temphome.html",posts=postdict,title="Home Page")

@app.route("/about")
def about():
    # return "<h2>This is the About Page</h2>"
    return render_template("fs_02_tempabout.html")


if __name__=="__main__":
    app.run(debug=1)