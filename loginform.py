from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)


@app.route('/')
def home(): 
    print("hello")
    return render_template('login.html')

@app.route('/success/<name1>')
def success_msg(name1):
    return f"welcome {name1}"
   

@app.route('/login_page',methods=['POST','GET'])
def login():
    if request.method == 'POST':
        uname = request.form['name']
        return redirect(url_for("success_msg",name1=uname))
    else:
         uname = request.args.get('name')
        #  uname="test"
         return redirect(url_for('success_msg',name1=uname))


# if __name__ == "__main__":

app.run(debug=True)
