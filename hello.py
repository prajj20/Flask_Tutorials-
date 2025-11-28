from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Heyy Flaask"

@app.route('/myname')
def name():
    return "I'm Prajakta"

app.run(debug=True)


