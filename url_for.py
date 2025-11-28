from flask import Flask ,redirect ,url_for
app = Flask(__name__)

@app.route('/')
def default_url():
    return "Default url"
@app.route('/student')
def Students():
    return "This is students Department"

@app.route('/faculty')
def Faculty():
    return "This is faculty department"
@app.route('/user/<name>')
def user(name):
    if name == 'student':
        return redirect(url_for('Students'))
    if name == 'faculty':
        return redirect(url_for('Faculty'))

app.run(debug=True)