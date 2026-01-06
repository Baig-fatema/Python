from flask import Flask
app=Flask(__name__)
# decorator
# home page of website
@app.route("/")
def hello():
    return "<h1>Home Page</h1>"