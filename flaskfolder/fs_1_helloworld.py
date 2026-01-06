from flask import Flask
app=Flask(__name__)

# home page of your website
@app.route('/')
def hello_world():
    return "Hello World"

# how to run the flask app 
# method 1
#  go to cmd and run ---> set FALSK_APP=filename.py
#  then ---> python -m flask run
# copy the url and paste in the chrome to see
# stop the running wesite usin CTRL+C
# method 2
# every time you have to re run the application even if you made small chage
# to avoid this 
# follows the following steps
# run i> set FLASK_DEBUG=1
    #  ii>  python -m flask run
    # no you dont need to go to cmd every time and rerun you can make the changes
    # just ny refreshing the page

# method 3
# run script without the env 
# write the following code in the bottom of the py file
# if __name__=='__main__':
#     app.run(debug=True)