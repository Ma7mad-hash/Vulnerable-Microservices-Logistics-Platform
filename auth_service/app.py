from flask import Flask,request,Response, jsonify,json
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///users.db'

db= SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(200),unique=True,nullable=False)
    password = db.Column(db.String(120),nullable=False)
    phone = db.Column(db.String(20))
    role = db.Column(db.String(10))

    def __repr__(self):
        return f'<User {self.username}>'




@app.route('/auth/register',methods=['POST'])
def regsister():
    data = request.get_json()

    if not data or 'username' not in data or 'password' not in data :
        return jsonify({"error":"Missing username or password"}),400
    
    
    username = data.get('username')
    password = data.get('password')


    if User.query.filter_by(username=username).first():
        return jsonify({"error":"username already exist"}),400


    new_user = User(**data)


    try:
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"message":"user was created successfully"}),201
    
    except:
        return jsonify({"error":"internal error"}),500




@app.route('/auth/login',methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not data or 'username' not in data or 'password' not in data :
        return jsonify({"error":"Missing username or password"}),400

    user = User.query.filter_by(username=username,password=password).first()

    if user:
        return jsonify({"message":f"welcome {username}","role":user.role,"phone":user.phone}),200    
    else:
        return jsonify({"error":"wrong credentials"}),401
    




@app.route('/auth/update',methods=['POST'])
def update():
    
    data = request.get_json()
    
    if not data or 'id' not in data :
        return jsonify({"error":"missing ID"}),400
    
    id = data.get('id')


    try:
        user = User.query.filter_by(id=id).update(data)
        db.session.commit()

        return jsonify({"message":"user updated successfully"}),200
    except:
        return jsonify({"error":"internal error"}),500




if __name__=='__main__':
    app.run(port = 5001,debug = True)