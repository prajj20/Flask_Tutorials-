from flask import Flask
app = Flask(__name__)

@app.route('/')
def display():
    return "heloo display"
#for string values
@app.route('/hello/<myname>')
def name(myname):
    return "heyy %s" %myname
# for integer value
@app.route('/<int:date>')
def data(date):
    return "today day is %d" %date
# for floating value
@app.route('/<float:floatDate>')
def checkFloat(floatDate):
    return "this float value %f" %floatDate

app.run(debug=True)
