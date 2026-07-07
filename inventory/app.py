from flask import Flask,request,Response, jsonify,json
from flask_sqlalchemy import SQLAlchemy





app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///inventory.db'

db= SQLAlchemy(app)



class Product(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(200),nullable=False)
    quantity = db.Column(db.Integer,nullable=False)

    def __repr__(self):
        return f'<Product {self.id}>' 

    def to_dict(self):
        return {
            "id":self.id,
            "name":self.name,
            "quantity":self.quantity
        }



@app.route('/inventory/items')
def get_all():

    prod_list = []
    all_prod = Product.query.all()
    for product in all_prod:
       prod_list.append(product.to_dict()) 
    return jsonify(prod_list)



@app.route('/inventory/add',methods=['POST'])
def add():
    data = request.get_json()
    name = data.get('name')
    quantity = data.get('quantity')

    new_product = Product(name=name,quantity=quantity)

    db.session.add(new_product)
    db.session.commit()

    return jsonify({"message":"success"}),201

@app.route('/inventory/view')
def view():
    file = request.args.get('file')
    with open(file,'r') as f:
        return f.read()



if __name__=="__main__":
    app.run(debug=True)