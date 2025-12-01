from flask import Flask 
from flask_mail import Mail, Message

app = Flask(__name__)

# name or ip address of email server
app.config['MAIL_SERVER'] = 'smtp.gmail.com'

# port number of server use
app.config['MAIL_PORT'] = 465

app.config['MAIL_USERNAME'] = "prajaktapawar072002@gmail.com"

# Use the 16-digit Google App Password
app.config['MAIL_PASSWORD'] = "gpzdbvzgpfmjcpig"

# Enable/disable Transport Security Layer encryption.
app.config['MAIL_USE_TLS'] = False

# Enable/disable Secure Sockets Layer encryption
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)

@app.route('/')
def index():
    msg = Message(
        'important mail',
        sender="prajaktabpawar04@gmail.com",
        recipients=['prajaktabpawar04@gmail.com']
    )
    msg.body = "Hello Flask message sent from Flask-Mail"
    mail.send(msg)
    return 'mail sent'

if __name__ == '__main__':
    app.run(debug=True)
