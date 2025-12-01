from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key="mysecretkey123"

users = {
    "user": "user123",
    "admin": "admin123",
    "praj": "praj123"
}

@app.route('/')
def home():
    if 'username' in session:
        return f"Welcome {session['username']} <br><a href='/logout'>Logout</a>"
    else:
        return redirect(url_for('session_login'))

@app.route('/session_login', methods=['POST','GET'])
def session_login():
    if request.method == 'POST':
        uname = request.form['username']
        password = request.form['password']

       
        if uname in users and users[uname] == password:
            session['username'] = uname
            return redirect(url_for('home'))

        return "Invalid credentials"

    return render_template('session_login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('session_login'))

if __name__ == '__main__':
    app.run(debug=True)
