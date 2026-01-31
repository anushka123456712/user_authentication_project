from werkzeug.security import generate_password_hash,check_password_hash
from flask import Flask, render_template,request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column,String,Integer

app= Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///user_data.db"
db=SQLAlchemy(app)

class User(db.Model):
    id=Column(Integer,primary_key=True)
    fullname=Column(String(100))
    email=Column(String(100))
    password=Column(String(100))
    username=Column(String(100))
    phonenumber=Column(String(15))
    gender=Column(String(10))
@app.route("/",methods=['POST','GET'])
def login():
    if request.method=='GET':
     return render_template("login.html")
    elif request.method=='POST':
     email=request.form.get('email')
     password=request.form.get('password')

     user=User.query.filter_by(email=email).first()
     if user:
         if check_password_hash(user.password,password):
             return render_template('profile.html')
         else:
             print("Password is incorrect!!!")
     else:
         print("Email not found!!!")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/signup",methods=['POST','GET'])
def signup():
    if request.method=='GET':
        return render_template("signup.html")
    elif request.method=='POST':
        name=request.form.get('name')
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        encrypted_password=generate_password_hash(password,method='pbkdf2:sha256')
        contact = request.form.get('contact')
        gender = request.form.get('gender')

        user=User.query.filter_by(email=email).first()
        if user:
            print("User with this email already exists!!!")
        else:
            new_user=User(fullname=name,email=email,username=username,password=encrypted_password,phonenumber=contact,gender=gender)
            db.session.add(new_user)
            db.session.commit()
            return render_template('login.html')

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)