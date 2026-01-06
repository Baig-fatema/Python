from flask import Flask

app=Flask(__name__)

# home page of the website
@app.route("/")  #decorator  
def Hello():
    return "Hello World Fatema"

@app.route("/about")
def About():
    return "<h3>This is the About Page</h3>"

# multiple route handeled by the same function
@app.route("/contact")
@app.route("/call")
def Contanct():
    return "<h2>This is the Contact Page</h2>"

if(__name__=="__main__"):
    app.run(debug=1)