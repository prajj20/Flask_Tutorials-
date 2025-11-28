from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/')
def home(): 
    return render_template('login.html')

@app.route('/success/<name1>')
def success(name1):
    return f"welcome {name1}"

@app.route('/login',methods=['POST','GET'])
def login():
    if request.method == 'POST':
        uname = request.form['name']
        return redirect(url_for('success',name1=uname))
    else:
         uname = request.args.get('name')
         return redirect(url_for('success',name1=uname))

app.run(debug=True)
  