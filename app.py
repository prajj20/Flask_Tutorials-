from flask import Flask ,render_template , abort ,request,flash
app = Flask(__name__)
app.secret_key = 'login'

@app.route('/<score>')
def home(score):
    return render_template('msg.html',name=score)
@app.route('/')
def default_page():
    dict = {
        "name":"prajj",
        "age":20,
        "city":"pune"
    }
    return render_template('msg.html',result=dict,name="prajj")

# --------------------error testing----------------------
@app.route('/error_test/<name>')
def error_test(name):
    if name[0].isdigit():
        abort(400) #bad request
    return "<h3>Heyyy Its cool Bro</h4>"
# --------------------------fteching data from form and show on html -----------------------------

# @app.route('/form_fetch')
# def form_fetch_data():
#     return render_template('form_fetch.html')
# import os
# @app.route('/sucess_form_data', methods=['POST','GET'])
# def form_fetch_result():
#     if request.method == 'POST':
#         result = request.form
#         f = request.files['file1']
#         filename = f.filename
#         file_path = os.path.join('static/uploads',filename)
#         f.save(file_path)
#     return render_template('form_Result.html', result=result , image_name=filename)


@app.route('/login')
def login():
    return render_template('user_login.html')

@app.route('/login_sucessfull',methods=['GET'])
def login_sucessfull():
    error = None
    uname = request.args.get('username')
    password = request.args.get('pass')
    if uname == "user" and password == "user123":
        flash("you are logged in")
        return render_template('user_msg.html',name=uname)
    else:
        # abort(401)
        error = 'invalid credentials'
        return render_template('user_login.html',error=error)

if __name__ == "__main__":
   app.run(debug=True)