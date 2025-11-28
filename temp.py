from flask import Flask ,render_template
app = Flask(__name__)

@app.route('/')
def display():
    # return "<html><body><h1>This is html page</h1></body></html>"
    return render_template('login.html')

app.run(debug=True)