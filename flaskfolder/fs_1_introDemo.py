from flask import Flask,render_template
app=Flask(__name__)

@app.route('/')
def Hello():
    return render_template('homeBoot.html')

@app.route('/about')
def About():
    return '<h2>This is the about page of Fatema</h2>'

@app.route('/demo')
def demo():
    return render_template('Demo.html')
if(__name__=="__main__"):
    app.run(debug=1)