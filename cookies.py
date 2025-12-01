from flask import Flask, make_response ,request , render_template

app = Flask(__name__)
# set cookies
@app.route('/')
def setCookies():
    res = make_response("cookies set")
    res.set_cookie("language","python")
    return res
# get cookies
@app.route('/get')
def getCookies():
    name = request.cookies.get("language")
    return name
@app.route('/visite_cookies')
def index():
    count = int(request.cookies.get('visite_page',0))
    count = count + 1
    msg = "vissited this page" + str(count)
    res = make_response(msg)
    res.set_cookie("visite_page",str(count))
    return res

@app.route('/home')
def home():
    return render_template('cookies_login.html')
@app.route('/login_details',methods=['POST','GET'])
def details():
    if request.method == 'POST':
        uname = request.form['username']
        output = "welcome " +uname
        res = make_response(output)
        res.set_cookie('username',uname)
        return res



if __name__ == '__main__':
    app.run(debug=True)