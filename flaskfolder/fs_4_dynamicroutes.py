from flask import Flask,render_template
app=Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    return render_template('flaskmarket.html')
# passing the template to website


# creating multiple rutes using the dynamic route
@app.route('/about/<username>')  #<username> var
def about(username):
    return f'<h3>This is the About page of {username}</h3>'
# going market 
@app.route('/market')
def market():
    return render_template('market.html')

if __name__=='__main__':
    app.run(debug=1)