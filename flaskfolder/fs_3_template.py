from flask import Flask,render_template
app=Flask(__name__)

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

if __name__=='__main__':
    app.run(debug=1)