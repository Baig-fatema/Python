from flask import Flask
app=Flask(__name__)
# decorator
# home page of website
@app.route("/")
def hello():
    return "INTRO PAGE"
# about page
@app.route("/about")
def About():
    return "<h1> About Page</h1>"
# contact
@app.route("/contact")
def Con():
    return "<h1> Contact</h1>"

# adding multiple route

# running the python app directly
if __name__=='__main__':
    app.run(debug=True)
