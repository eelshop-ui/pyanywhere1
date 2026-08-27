from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    products = [
        {"name": "巧克力", "price": 50,'image':'c1.JPG'},
        {"name": "餅乾", "price": 30,'image':'c2.JPG'},
        {"name": "糖果", "price": 20,'image':'c3.JPG'}
    ]

    return render_template("index.html", products=products)


