from flask import Flask , request ,render_template
from flask_mysqldb import MySQL
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:%23pinky%21%402002@localhost/flask_database"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 
app.secret_key = 'connectiondb'

db = SQLAlchemy(app)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '#pinky!@2002'
app.config['MYSQL_DB'] = 'flask_database'

mysql = MySQL(app)



class User(db.Model):
    __tablename__ = 'User'
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(80),unique=True,nullable=False)
    email = db.Column(db.String(80),unique=True,nullable=False)
    password = db.Column(db.String(80),unique=True,nullable=False)


with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template("db_login.html")

@app.route('/register',methods=['POST'])
def register():
    # return "DB Connected Successfully!"
    if request.method == 'POST':
       uname = request.form['name']
       email = request.form['email']
       password = request.form['pass']
       entry = User(username=uname,email=email,password=password)
       db.session.add(entry)
       db.session.commit()
       return "succesfull register"


if __name__ == '__main__':
    app.run(debug=True)
