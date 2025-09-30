from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username =  db.Column(db.String(20), nullable=False, unique=True)
    password = db.Column(db.String(256), nullable=False)
    name = db.Column(db.String(50), nullable = False)
    contact_num = db.Column(db.String(50), nullable = False)
    email = db.Column(db.String(50), nullable = False, unique = True )

    def __init__(self, username, password, name, contact_num, email):
        self.username = username
        self.set_password(password)
        self.name = name
        self.contact_num = contact_num
        self.email = email

    def get_json(self):
        return{
            'ID': self.id,
            'Username': self.username,
            'Name': self.name,
            'Contact Number': self.contact_num,
            'Email': self.email

        }

    def set_password(self, password):

        """Create hashed password."""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):

        """Check hashed password."""
        return check_password_hash(self.password, password)
    
    def contact_support(self, subject, message):

        message_support = { 
            "User ID" : self.id,
            'Username': self.username,
            'Email': self.email,
            "Subject" : subject,
            "Message" : message
        }

        print("Support request submitted: ", message_support)

        return "Your request has been logged. We'll get back to you soon!"

